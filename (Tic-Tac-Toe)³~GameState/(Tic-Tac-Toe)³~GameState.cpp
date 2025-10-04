#include <pybind11\pybind11.h>
#include <pybind11\stl.h>
#include <array>
#include <set>
#include <algorithm>

#define _DEBUG_MODE 0

namespace py = pybind11;
// HELPER MACROS
#define __GET_POS(data, pos) ((pos) == 0 ? (data).data0 : (pos) == 1 ? (data).data1 : (pos) == 2 ? (data).data2 : (data).data3)
#define __SET_POS(data, pos, value)	((pos) == 0 ? ((data).data0 = value) : (pos) == 1 ? ((data).data1 = value) : (pos) == 2 ? ((data).data2 = value) : ((data).data3 = value))

#define _GET_DATA(data, pos) __GET_POS(data[(pos) / 4], (pos) % 4)
#define _SET_DATA(data, pos, value) __SET_POS(data[(pos) / 4], (pos) % 4, value)

#define GET_CELL(data, MegaBoardNumber, BoardNumber, CellNumber) _GET_DATA(data, 81 * (MegaBoardNumber) + 9 * (BoardNumber) + (CellNumber))
#define SET_CELL(data, MegaBoardNumber, BoardNumber, CellNumber, value) _SET_DATA(data, 81 * (MegaBoardNumber) + 9 * (BoardNumber) + (CellNumber), value)

#define GET_BOARD(data, MegaBoardNumber, BoardNumber) _GET_DATA(data, 9 * (MegaBoardNumber) + (BoardNumber))
#define SET_BOARD(data, MegaBoardNumber, BoardNumber, value) _SET_DATA(data, 9 * (MegaBoardNumber) + (BoardNumber), value)

#define GET_MEGABOARD(data, MegaBoardNumber) _GET_DATA(data, MegaBoardNumber)
#define SET_MEGABOARD(data, MegaBoardNumber, value) _SET_DATA(data, MegaBoardNumber, value)

#pragma warning(disable: 26812)

constexpr const char* MegaBoardNumList_NumAsStr[] = { ":one:", ":two:", ":three:", ":four:", ":five:", ":six:", ":seven:", ":eight:", ":nine:" };

enum Data : uint8_t {
	Naught       = 0b00,
	Cross        = 0b01,
	None         = 0b10,
	Draw         = 0b11,
};

enum LevelInfo : uint8_t {
	Easy, Medium, Hard, Impossible
};

enum WinPos : uint8_t {
	NoWin, Top, MiddleH, Bottom, Left, MiddleV, Right, DiagTLBR, DiagTRBL
};

enum MoveResult : uint8_t {
	WrongNumberMegaBoard,
	WrongNumberBoard,
	WrongNumberCell,
	FilledMegaBoard,
	FilledBoard,
	FilledCell,
	GameWin,
	GameDraw,
	DrawMegaBoard,
	WinMegaBoard,
	DrawBoard,
	WinBoard,
	Normal,
	FirstMove
};

enum AddPlayerResult : uint8_t {
	PlayerAdded			= 0,
	SinglePlayer		= 1,
	PlayerInGiven		= 2,
	PlayerInOppGiven	= 3,
};

struct DataType {
	uint8_t data0 : 2;
	uint8_t data1 : 2;
	uint8_t data2 : 2;
	uint8_t data3 : 2;

	constexpr DataType(Data d0 = None, Data d1 = None, Data d2 = None, Data d3 = None) noexcept : data0(d0), data1(d1), data2(d2), data3(d3) {}
	
	constexpr Data operator[](unsigned char pos) const {
		return Data(__GET_POS(*this, pos));
	}
};

constexpr inline const char* get_emoji(const DataType* tttboard_grp, unsigned startpos, unsigned position, bool has_external_emoji_perm, bool is_MegaBoard_NumList = false) noexcept;

union Player {
	uint64_t S;
	std::set<uint64_t> M;
	constexpr Player(uint64_t P = 0) : S{ P } {}
	Player(std::set<uint64_t>&& P) : M{ std::move(P) } {}
	~Player() {}
};

constexpr inline uint32_t int_ceil(float f)
{
	const int i = static_cast<uint32_t>(f);
	return f > i ? i + 1 : i;
}

struct GameState {
#if _DEBUG_MODE
	// PyCompat::GameState
	std::array<DataType, 183> GameState_ = {};

	// PyCompat::WinnerLvl1
	std::array<DataType, 21> WinnerLvl1 = {};
	
	// PyCompat::WinnerLvl2
	std::array<DataType, 3> WinnerLvl2 = {};
	
	// GameState main contents duh!
	DataType* m_GameState = &GameState_[0];

	// GameState Winner-of-Boards duh!
	DataType* m_WinnerLvl1 = &WinnerLvl1[0];
	
	// GameState Winner-of-MegaBoards duh!
	DataType* m_WinnerLvl2 = &WinnerLvl2[0];
#else
	// GameState main contents duh!
	DataType m_GameState[183] = {};
	
	// GameState Winner-of-Boards duh!
	DataType m_WinnerLvl1[21] = {};

	// GameState Winner-of-MegaBoards duh!
	// Also, contains a flag: m_WinnerLvl2[2].data3 == 
	DataType m_WinnerLvl2[3] = {};
#endif	
	/*
	PVE: whether the game is PVE or PVP:
		true → PVE,
		false → PVP	
	*/
	const uint8_t PVE : 1;
	/*
	Multiplayer: whether the game is Multiplayer or Singleplayer:
		true → Multiplayer
		false → Singleplayer
	*/
	const uint8_t Multiplayer : 1;
	/*
	Casual: whether the game is Casual or Ranked:
		true → Casual
		false → Ranked
	*/
	const uint8_t Casual : 1;
	// Level: the Level of the PVE mode, only meant to be accessed during a PVE game
	const uint8_t Level : 2;
	/*
	Turn: whether Player0 or Player1 is active:
		true → Player1
		false → Player0
	*/
	uint8_t Turn : 1;
	// MoveCount: whether to increment the moves_data or not, irrelevant during a casual game
	uint8_t MoveCount : 2;

	Player Player0; // Player0 Refers to "O"
	Player Player1; // Player1 Refers to "X"

	// PVP constuctors
	constexpr GameState(uint64_t  player0,          uint64_t  player1,	bool Casual)	noexcept :			PVE{ 0 },	Multiplayer{ 0 },	Casual{ Casual },	Turn{ 1 },	Player0{           player0  },	Player1{           player1  }, Level{ Easy },	MoveCount{ 0 }	{}
	GameState( std::set<uint64_t> player0, std::set<uint64_t> player1,	bool Casual)	noexcept :			PVE{ 0 },	Multiplayer{ 1 },	Casual{ Casual },	Turn{ 1 },	Player0{ std::move(player0) },	Player1{ std::move(player1) }, Level{ Easy },	MoveCount{ 0 }	{}

	// PVE constuctors
	constexpr GameState(uint64_t  player,			LevelInfo level,	bool Casual)	noexcept :			PVE{ 1 },	Multiplayer{ 0 },	Casual{ Casual },	Turn{ 1 },	Player0{ std::move(player) },	Level(level), MoveCount{ 0 }	{}
	GameState( std::set<uint64_t> player,			LevelInfo level,	bool Casual)	noexcept :			PVE{ 1 },	Multiplayer{ 1 },	Casual{ Casual },	Turn{ 1 },	Player0{ std::move(player) },	Level(level), MoveCount{ 0 }	{}

	~GameState() {
		if (this->Multiplayer) {
			Player0.M.~set();
			Player1.M.~set();
		}
	}

	// isCasual just gives said flag
	bool isCasual() noexcept {
		return this->Casual;
	}

	// isSingleplayer just gives said flag [inverse of isMultiplayer]
	bool isSingleplayer() noexcept {
		return !this->Multiplayer;
	}

	// isMultiplayer just gives said flag
	bool isMultiplayer() noexcept {
		return this->Multiplayer;
	}

	// isPVE just gives said flag
	bool isPVE() noexcept {
		return this->PVE;
	}

	// isPVP just gives said flag [inverse of isPVP]
	bool isPVP() noexcept {
		return !this->PVE;
	}

	// getLevel() just gives said flag but casted to LevelInfo
	LevelInfo getLevel() noexcept {
		return LevelInfo(this->Level);
	}
	
	static Data GetWinner(const DataType* tttboard_grp, uint8_t MegaBoardNumber, uint8_t BoardNumber) noexcept {
		const Data board[9] = {
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 0)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 1)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 2)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 3)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 4)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 5)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 6)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 7)),
			Data(GET_CELL(tttboard_grp, MegaBoardNumber, BoardNumber, 8))
		};

		if (board[0] == board[1] && board[0] == board[2] && board[0] != None)
			return board[0];
		else if (board[3] == board[4] && board[3] == board[5] && board[3] != None)
			return board[3];
		else if (board[6] == board[7] && board[6] == board[8] && board[6] != None)
			return board[6];
		else if (board[0] == board[3] && board[0] == board[6] && board[0] != None)
			return board[0];
		else if (board[1] == board[4] && board[1] == board[7] && board[1] != None)
			return board[1];
		else if (board[2] == board[5] && board[2] == board[8] && board[2] != None)
			return board[2];
		else if (board[0] == board[4] && board[0] == board[8] && board[0] != None)
			return board[0];
		else if (board[2] == board[4] && board[2] == board[6] && board[2] != None)
			return board[2];
		else if (board[0] != None && board[1] != None && board[2] != None
			  && board[3] != None && board[4] != None && board[5] != None
			  && board[6] != None && board[7] != None && board[8] != None)
			return Draw;
		else
			return None;
	}
	
	static WinPos GetWinnerPos(const DataType tttboard_grp[3], unsigned short startpos) noexcept {
		if (_GET_DATA(tttboard_grp, 0 + startpos) == _GET_DATA(tttboard_grp, 1 + startpos) && _GET_DATA(tttboard_grp, 0 + startpos) == _GET_DATA(tttboard_grp, 2 + startpos) && _GET_DATA(tttboard_grp, 0 + startpos) != None)
			return Top;
		else if (_GET_DATA(tttboard_grp, 3 + startpos) == _GET_DATA(tttboard_grp, 4 + startpos) && _GET_DATA(tttboard_grp, 3 + startpos) == _GET_DATA(tttboard_grp, 5 + startpos) && _GET_DATA(tttboard_grp, 3 + startpos) != None)
			return MiddleH;
		else if (_GET_DATA(tttboard_grp, 6 + startpos) == _GET_DATA(tttboard_grp, 7 + startpos) && _GET_DATA(tttboard_grp, 6 + startpos) == _GET_DATA(tttboard_grp, 8 + startpos) && _GET_DATA(tttboard_grp, 6 + startpos) != None)
			return Bottom;
		else if (_GET_DATA(tttboard_grp, 0 + startpos) == _GET_DATA(tttboard_grp, 3 + startpos) && _GET_DATA(tttboard_grp, 0 + startpos) == _GET_DATA(tttboard_grp, 6 + startpos) && _GET_DATA(tttboard_grp, 0 + startpos) != None)
			return Left;
		else if (_GET_DATA(tttboard_grp, 1 + startpos) == _GET_DATA(tttboard_grp, 4 + startpos) && _GET_DATA(tttboard_grp, 1 + startpos) == _GET_DATA(tttboard_grp, 7 + startpos) && _GET_DATA(tttboard_grp, 1 + startpos) != None)
			return MiddleV;
		else if (_GET_DATA(tttboard_grp, 2 + startpos) == _GET_DATA(tttboard_grp, 5 + startpos) && _GET_DATA(tttboard_grp, 2 + startpos) == _GET_DATA(tttboard_grp, 8 + startpos) && _GET_DATA(tttboard_grp, 2 + startpos) != None)
			return Right;
		else if (_GET_DATA(tttboard_grp, 0 + startpos) == _GET_DATA(tttboard_grp, 4 + startpos) && _GET_DATA(tttboard_grp, 0 + startpos) == _GET_DATA(tttboard_grp, 8 + startpos) && _GET_DATA(tttboard_grp, 0 + startpos) != None)
			return DiagTLBR;
		else if (_GET_DATA(tttboard_grp, 2 + startpos) == _GET_DATA(tttboard_grp, 4 + startpos) && _GET_DATA(tttboard_grp, 2 + startpos) == _GET_DATA(tttboard_grp, 6 + startpos) && _GET_DATA(tttboard_grp, 2 + startpos) != None)
			return DiagTRBL;
		else 
			return NoWin;
	}

	std::set<uint64_t> get_playing_players_set() {
		if (this->Multiplayer) {
			return (this->Turn ? this->Player1 : this->Player0).M;
		}
		else {
			return std::set{ (this->Turn ? this->Player1 : this->Player0).S };
		}
	}

	std::set<uint64_t> get_nonplaying_players_set() {
		if (this->Multiplayer) {
			return (this->Turn ? this->Player0 : this->Player1).M;
		}
		else {
			return std::set{ (this->Turn ? this->Player0 : this->Player1).S };
		}
	}

	std::set<uint64_t> get_all_players_set() {
		std::set<uint64_t> res;
		const auto s1 = this->get_playing_players_set();
		const auto s2 = this->get_nonplaying_players_set();
		std::set_union(s1.begin(), s1.end(), s2.begin(), s2.end(), std::inserter(res, res.begin()));
		return res;
	}
	 
	static char multiplayer_team_name[];
	static char singleplayer_team_name[];

	const char* get_current_mention() {
		if (this->Multiplayer) {
			GameState::multiplayer_team_name[6] = this->Turn ? 'x' : 'o';
			return GameState::multiplayer_team_name;
		}
		else {
			snprintf(singleplayer_team_name, 24, "<@%llu>", (this->Turn ? this->Player1 : this->Player0).S);
			return GameState::singleplayer_team_name;
		}
	}

	const char* get_opponent_mention() {
		if (this->Multiplayer) {
			GameState::multiplayer_team_name[6] = this->Turn ? 'o' : 'x';
			return GameState::multiplayer_team_name;
		}
		else {
			snprintf(singleplayer_team_name, 24, "<@%llu>", (this->Turn ? this->Player0 : this->Player1).S);
			return GameState::singleplayer_team_name;
		}
	}
	inline const char* get_mention(Data team) {
		if (team == None) {
			return "";
		}
		else if (this->Multiplayer) {
			GameState::multiplayer_team_name[6] = team ? 'x' : 'o';
			return GameState::multiplayer_team_name;
		}
		else {
			snprintf(singleplayer_team_name, 24, "<@%llu>", (team ? this->Player1 : this->Player0).S);
			return GameState::singleplayer_team_name;
		}
	}

	const char* get_mention_of(bool team) {
		if (this->Multiplayer) {
			GameState::multiplayer_team_name[6] = team ? 'x' : 'o';
			return GameState::multiplayer_team_name;
		}
		else {
			snprintf(singleplayer_team_name, 24, "<@%llu>", (team ? this->Player1 : this->Player0).S);
			return GameState::singleplayer_team_name;
		}
	}

	MoveResult move(int MegaBoardNumber, int BoardNumber, int CellNumber) {
		if (MegaBoardNumber > 8 || MegaBoardNumber < 0)
			return WrongNumberMegaBoard;
		else if (BoardNumber > 8 || BoardNumber < 0)
			return WrongNumberBoard;
		else if (CellNumber > 8 || CellNumber < 0)
			return WrongNumberCell;
		else if (GET_MEGABOARD(this->m_WinnerLvl2, MegaBoardNumber) != None) // MegaBoard #MegaBoardNumber is already filled
			return FilledMegaBoard;
		else if (GET_BOARD(this->m_WinnerLvl1, MegaBoardNumber, BoardNumber) != None) // Board (MegaBoardNumber, BoardNumber) is already filled
			return FilledBoard;
		else if (GET_CELL(this->m_GameState, MegaBoardNumber, BoardNumber, CellNumber) != None) // Cell (MegaBoardNumber, BoardNumber, CellNumber) is already filled
			return FilledCell;
		else {
			SET_CELL(this->m_GameState, MegaBoardNumber, BoardNumber, CellNumber, this->Turn);
			this->Turn = !(this->Turn);
			if (this->MoveCount != 2) {
				++(this->MoveCount);
				if (this->Casual)
					return Normal;
				else
					return FirstMove;
			}
			const uint8_t temp0 = SET_BOARD(this->m_WinnerLvl1, MegaBoardNumber, BoardNumber, GameState::GetWinner(this->m_GameState, MegaBoardNumber, BoardNumber));
			if (temp0 == Draw) {
				for (int8_t i = 0; i < 9; ++i) {
					SET_CELL(this->m_GameState, MegaBoardNumber, BoardNumber, i, None);
				}
				return DrawBoard;
			}
			else if (temp0 == None) {
				return Normal;
			}
			else {
				const uint8_t temp1 = SET_MEGABOARD(this->m_WinnerLvl2, MegaBoardNumber, GameState::GetWinner(this->m_WinnerLvl1, 0, MegaBoardNumber));
				if (temp1 == Draw) {
					for (int8_t i = 0; i < 9; ++i) {
						for (int8_t j = 0; j < 9; ++j) {
							SET_CELL(this->m_GameState, MegaBoardNumber, i, j, None);
						}
					}
					return DrawMegaBoard;
				}
				else if (temp1 == None) {
					return WinBoard;
				}
				else {
					const uint8_t temp2 = GameState::GetWinner(this->m_WinnerLvl2, 0, 0);
					if (temp2 == Draw) {
						return GameDraw;
					}
					else if (temp2 == None) {
						return WinMegaBoard;
					}
					else {
						return GameWin;
					}
				}
			}
		}
	}

	AddPlayerResult add_player(bool group, uint64_t player_id) {
		if (this->isSingleplayer()) {
			return SinglePlayer;
		}
		else if ((group ? Player0 : Player1).M.count(player_id)) {
			return PlayerInGiven;
		}
		else if ((group ? Player1 : Player0).M.count(player_id)) {
			return PlayerInOppGiven;
		}
		else {
			(group ? Player0 : Player1).M.insert(player_id);
			return PlayerAdded;
		}
	}

	AddPlayerResult add_player_current(uint64_t player_id) {
		if (this->isSingleplayer()) {
			return SinglePlayer;
		}
		else if ((this->Turn ? Player0 : Player1).M.count(player_id)) {
			return PlayerInGiven;
		}
		else if ((this->Turn ? Player1 : Player0).M.count(player_id)) {
			return PlayerInOppGiven;
		}
		else {
			(this->Turn ? Player0 : Player1).M.insert(player_id);
			return PlayerAdded;
		}
	}

	AddPlayerResult add_player_opponent(uint64_t player_id) {
		if (this->isSingleplayer()) {
			return SinglePlayer;
		}
		else if ((this->Turn ? Player1 : Player0).M.count(player_id)) {
			return PlayerInGiven;
		}
		else if ((this->Turn ? Player0 : Player1).M.count(player_id)) {
			return PlayerInOppGiven;
		}
		else {
			(this->Turn ? Player1 : Player0).M.insert(player_id);
			return PlayerAdded;
		}
	}

	std::pair<std::string, std::string> get_emoji_list_of_board(uint8_t MegaBoardNumber, uint8_t BoardNumber, bool has_ext_emojis) {
		std::pair<std::string, std::string> ret = std::pair<std::string, std::string>{};
		ret.first.reserve(450);
		for (uint8_t CellNumber = 0; CellNumber < 9; ++CellNumber) {
			ret.first += get_emoji(this->m_GameState, MegaBoardNumber * 81 + BoardNumber * 9, CellNumber, has_ext_emojis);
			if (CellNumber % 3 == 2)
				ret.first += '\n';
		}
		ret.second = get_mention(Data(GET_BOARD(this->m_WinnerLvl1, MegaBoardNumber, BoardNumber)));
		return ret;
	}

	std::pair<std::array<std::string, 9>, std::pair<std::string, std::string>> get_emoji_list_of_megaboard(uint8_t MegaBoardNumber, bool has_ext_emojis) {
		std::pair<std::array<std::string, 9>, std::pair<std::string, std::string>> ret{};
		for (auto& x : ret.first)
			x.reserve(450);
		ret.second.first.reserve(450);
		ret.second.second = get_mention(Data(GET_MEGABOARD(this->m_WinnerLvl2, MegaBoardNumber)));
		for (uint8_t BoardNumber = 0; BoardNumber < 9; ++BoardNumber) {
			for (uint8_t CellNumber = 0; CellNumber < 9; ++CellNumber) {
				ret.first[BoardNumber] += get_emoji(this->m_GameState, MegaBoardNumber * 81 + BoardNumber * 9, CellNumber, has_ext_emojis);
				if (CellNumber % 3 == 2)
					ret.first[BoardNumber] += '\n';
			}
			ret.second.first += get_emoji(this->m_WinnerLvl1, MegaBoardNumber * 9, BoardNumber, has_ext_emojis, true);
			if (BoardNumber % 3 == 2)
				ret.second.first += '\n';
		}
		return ret;
	}

	std::pair<std::array<std::string, 9>, std::string> get_emoji_list_of_whole(bool has_ext_emojis) {
		std::pair<std::array<std::string, 9>, std::string> ret{};
		for (auto& x : ret.first)
			x.reserve(450);
		ret.second.reserve(450);
		for (uint8_t MegaBoardNumber = 0; MegaBoardNumber < 9; ++MegaBoardNumber) {
			for (uint8_t BoardNumber = 0; BoardNumber < 9; ++BoardNumber) {
				ret.first[MegaBoardNumber] += get_emoji(this->m_WinnerLvl1, MegaBoardNumber * 9, BoardNumber, has_ext_emojis);
				if (BoardNumber % 3 == 2)
					ret.first[MegaBoardNumber] += '\n';
			}
			ret.second += get_emoji(this->m_WinnerLvl2, 0, MegaBoardNumber, has_ext_emojis, true);
			if (MegaBoardNumber % 3 == 2)
				ret.second += '\n';
		}
		return ret;
	}
};


char GameState::multiplayer_team_name[] = "team :$:";
char GameState::singleplayer_team_name[24] = "";

#if NDEBUG
static_assert(sizeof(GameState) == 240, "BBRRUUHHBRUHBRUH");
#else
static_assert(sizeof(GameState) == 256, "BBRRUUHHBRUHBRUH");
#endif
constexpr const char emojis[3][9][9][51] = { 
	{ // Naught (O) at index 0
		{ // No Winner (all will be plain naughts)
			"<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>"
		},
		{ // Top Horizontal Winner
			"<:Naught_Horizontal__Left:823493891260284958>", "<:Naught_Horizontal__Middle:823493860482613248>", "<:Naught_Horizontal__Right:823493537764343829>",
			"<:Naught__Plain:823419716357062717>",           "<:Naught__Plain:823419716357062717>",             "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>",           "<:Naught__Plain:823419716357062717>",             "<:Naught__Plain:823419716357062717>"
		},
		{ // Middle Horizontal Winner
			"<:Naught__Plain:823419716357062717>",           "<:Naught__Plain:823419716357062717>",             "<:Naught__Plain:823419716357062717>",
			"<:Naught_Horizontal__Left:823493891260284958>", "<:Naught_Horizontal__Middle:823493860482613248>", "<:Naught_Horizontal__Right:823493537764343829>",
			"<:Naught__Plain:823419716357062717>",           "<:Naught__Plain:823419716357062717>",             "<:Naught__Plain:823419716357062717>"
		},
		{ // Bottom Horizontal Winner
			"<:Naught__Plain:823419716357062717>",           "<:Naught__Plain:823419716357062717>",             "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>",           "<:Naught__Plain:823419716357062717>",             "<:Naught__Plain:823419716357062717>",
			"<:Naught_Horizontal__Left:823493891260284958>", "<:Naught_Horizontal__Middle:823493860482613248>", "<:Naught_Horizontal__Right:823493537764343829>"
		},
		{ // Left Vertical Winner
			"<:Naught_Vertical__Top:823493976757108766>",    "<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>",
			"<:Naught_Vertical__Middle:823493945123536908>", "<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>",
			"<:Naught_Vertical__Bottom:823493922495135764>", "<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>"
		},
		{ // Middle Vertical Winner
			"<:Naught__Plain:823419716357062717>","<:Naught_Vertical__Top:823493976757108766>",    "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>","<:Naught_Vertical__Middle:823493945123536908>", "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>","<:Naught_Vertical__Bottom:823493922495135764>", "<:Naught__Plain:823419716357062717>"
		},
		{ // Right Vertical Winner
			"<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>","<:Naught_Vertical__Top:823493976757108766>",
			"<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>","<:Naught_Vertical__Middle:823493945123536908>",
			"<:Naught__Plain:823419716357062717>", "<:Naught__Plain:823419716357062717>","<:Naught_Vertical__Bottom:823493922495135764>"
		},
		{ // Top-Left → Bottom-Right Diagonal Winner
			"<:Naught_Diagonal_TLBR__TL:823494658696151130>", "<:Naught__Plain:823419716357062717>",                "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>",            "<:Naught_Diagonal_TLBR__Middle:823494166935240744>", "<:Naught__Plain:823419716357062717>",
			"<:Naught__Plain:823419716357062717>",            "<:Naught__Plain:823419716357062717>",                 "<:Naught_Diagonal_TLBR__BR:823494056268791819>"},
		{ // Top-Right → Bottom-Left Diagonal Winner
			"<:Naught__Plain:823419716357062717>",            "<:Naught__Plain:823419716357062717>",                "<:Naught_Diagonal_TRBL__TR:823494780528623637>",
			"<:Naught__Plain:823419716357062717>",            "<:Naught_Diagonal_TRBL__Middle:823494742384836618>", "<:Naught__Plain:823419716357062717>",
			"<:Naught_Diagonal_TRBL__BL:823494722932047872>", "<:Naught__Plain:823419716357062717>",                "<:Naught__Plain:823419716357062717>"
		}
	},
	{ // Cross(X) at index 1
		{ // No Winner (all will be plain crosses)
			"<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>"
		},
		{ // Top Horizontal Winner
			"<:Cross_Horizontal__Left:823416721724407838>", "<:Cross_Horizontal__Middle:823416720525099039>", "<:Cross_Horizontal__Right:823416720068575314>",
			"<:Cross__Plain:823416650518233089>",           "<:Cross__Plain:823416650518233089>",             "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>",           "<:Cross__Plain:823416650518233089>",             "<:Cross__Plain:823416650518233089>"
		},
		{ // Middle Horizontal Winner
			"<:Cross__Plain:823416650518233089>",           "<:Cross__Plain:823416650518233089>",             "<:Cross__Plain:823416650518233089>",
			"<:Cross_Horizontal__Left:823416721724407838>", "<:Cross_Horizontal__Middle:823416720525099039>", "<:Cross_Horizontal__Right:823416720068575314>",
			"<:Cross__Plain:823416650518233089>",           "<:Cross__Plain:823416650518233089>",             "<:Cross__Plain:823416650518233089>"
		},
		{ // Bottom Horizontal Winner
			"<:Cross__Plain:823416650518233089>",           "<:Cross__Plain:823416650518233089>",             "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>",           "<:Cross__Plain:823416650518233089>",             "<:Cross__Plain:823416650518233089>",
			"<:Cross_Horizontal__Left:823416721724407838>", "<:Cross_Horizontal__Middle:823416720525099039>", "<:Cross_Horizontal__Right:823416720068575314>",
		},
		{ // Left Vertical Winner
			"<:Cross_Vertical__Top:823417303613964308>",    "<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>",
			"<:Cross_Vertical__Middle:823417266338922546>", "<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>",
			"<:Cross_Vertical__Bottom:823417237754609674>", "<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>"
		},
		{ // Middle Vertical Winner
			"<:Cross__Plain:823416650518233089>", "<:Cross_Vertical__Top:823417303613964308>",    "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>", "<:Cross_Vertical__Middle:823417266338922546>", "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>", "<:Cross_Vertical__Bottom:823417237754609674>", "<:Cross__Plain:823416650518233089>"
		},
		{ // Right Vertical Winner
			"<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>", "<:Cross_Vertical__Top:823417303613964308>",
			"<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>", "<:Cross_Vertical__Middle:823417266338922546>",
			"<:Cross__Plain:823416650518233089>", "<:Cross__Plain:823416650518233089>", "<:Cross_Vertical__Bottom:823417237754609674>"
		},
		{ // Top-Left → Bottom-Right Diagonal Winner
			"<:Cross_Diagonal_TLBR__TL:823417490591055902>", "<:Cross__Plain:823416650518233089>",                "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>",            "<:Cross_Diagonal_TLBR__Middle:823417432764710953>", "<:Cross__Plain:823416650518233089>",
			"<:Cross__Plain:823416650518233089>",            "<:Cross__Plain:823416650518233089>",                "<:Cross_Diagonal_TLBR__BR:823417383581777950>"
		},
		{ // Top-Right → Bottom-Left Diagonal Winner
			"<:Cross__Plain:823416650518233089>",            "<:Cross__Plain:823416650518233089>",                "<:Cross_Diagonal_TRBL__TR:823417716928020510>",
			"<:Cross__Plain:823416650518233089>",            "<:Cross_Diagonal_TRBL__Middle:823417666923397130>", "<:Cross__Plain:823416650518233089>",
			"<:Cross_Diagonal_TRBL__BL:823417608127643658>", "<:Cross__Plain:823416650518233089>",                "<:Cross__Plain:823416650518233089>"
		}
	}
};

constexpr const char* NoExternalEmojiPerm_Emojis[] = { ":o:", ":x:", ":black_large_square:" };
constexpr const char* blank_square_emoji = "<:Blank__Plain:823509560748408862>";
constexpr const char* blank_square_emoji_noext = ":black_large_square:";

constexpr inline const char* get_emoji(const DataType *tttboard_grp, unsigned startpos, unsigned position, bool has_external_emoji_perm, bool is_MegaBoard_NumList) noexcept {
	if (const auto x = _GET_DATA(tttboard_grp, startpos + position); x != None) {
		if (has_external_emoji_perm) [[likely]] {
			return emojis[x][GameState::GetWinnerPos(tttboard_grp, startpos)][position];
		}
		else [[unlikely]] {
			return NoExternalEmojiPerm_Emojis[x];
		}
	}
	else {
		if (is_MegaBoard_NumList) [[unlikely]]
			return MegaBoardNumList_NumAsStr[position];
		else [[likely]]
			if (has_external_emoji_perm) [[likely]]
				return blank_square_emoji;
			else [[unlikely]]
				return blank_square_emoji_noext;
	}
}

PYBIND11_MODULE(gamestate, m) {
	using namespace py::literals;
	py::class_<GameState>(m, "GameState"																						)
		.def(py::init<         uint64_t, uint64_t, bool>()																		)
		.def(py::init<std::set<uint64_t>, std::set< uint64_t>, bool>()															)
		.def(py::init<         uint64_t, LevelInfo, bool>()																		)
		.def(py::init<std::set<uint64_t>, LevelInfo, bool>()																	)
		.def("isCasual", &GameState::isCasual																					)
		.def("isSingleplayer", &GameState::isSingleplayer																		)
		.def("isMultiplayer", &GameState::isMultiplayer																			)
		.def("isPVP", &GameState::isPVP																							)
		.def("isPVE", &GameState::isPVE																							)
		.def("getLevel", &GameState::getLevel																					)
		.def("get_nonplaying_players_set", &GameState::get_nonplaying_players_set												)
		.def("get_playing_players_set", &GameState::get_playing_players_set														)
		.def("get_all_players", &GameState::get_all_players_set																	)
		.def("move", &GameState::move, "MegaBoardNumber"_a, "BoardNumber"_a, "CellNumber"_a										)
		.def("get_current_mention", &GameState::get_current_mention																)
		.def("get_opponent_mention", &GameState::get_opponent_mention															)
		.def("get_mention", &GameState::get_mention_of, "Team"_a																)
		.def("get_board_strs", &GameState::get_emoji_list_of_board, "MegaBoardNumber"_a, "BoardNumber"_a, "has_ext_emojis"_a	)
		.def("get_megaboard_strs", &GameState::get_emoji_list_of_megaboard, "MegaBoardNumber"_a, "has_ext_emojis"_a				)
		.def("get_whole_board_strs", &GameState::get_emoji_list_of_whole, "has_ext_emojis"_a									)
		.def("add_player", &GameState::add_player, "group"_a, "PlayerID"_a														)
		.def("add_player_current", &GameState::add_player_current, "PlayerID"_a													)
		.def("add_player_opponent", &GameState::add_player_opponent, "PlayerID"_a												);
	py::enum_<LevelInfo>(m, "LevelInfo"		)
		.value("Easy",			Easy		)
		.value("Medium",		Medium		)
		.value("Hard",			Hard		)
		.value("Impossible",	Impossible	);
	py::enum_<MoveResult>(m, "Moved"							)
		.value("WrongNumberMegaBoard",	WrongNumberMegaBoard	)	
		.value("WrongNumberBoard",		WrongNumberBoard		)
		.value("WrongNumberCell",		WrongNumberCell			)
		.value("FilledMegaBoard",		FilledMegaBoard			)
		.value("FilledBoard",			FilledBoard				)
		.value("FilledCell",			FilledCell				)
		.value("GameWin",				GameWin					)
		.value("GameDraw",				GameDraw				)
		.value("DrawMegaBoard",			DrawMegaBoard			)
		.value("WinMegaBoard",			WinMegaBoard			)
		.value("DrawBoard",				DrawBoard				)
		.value("WinBoard",				WinBoard				)
		.value("Normal",				Normal					)
		.value("FirstMove",				FirstMove				);
	py::enum_<AddPlayerResult>(m, "AddPlayerResult"	)
		.value("PlayerAdded",		PlayerAdded		)
		.value("SinglePlayer",		SinglePlayer	)
		.value("PlayerInGiven",		PlayerInGiven	)
		.value("PlayerInOppGiven",	PlayerInOppGiven);
}