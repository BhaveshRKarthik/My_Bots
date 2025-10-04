import discord
import discord.ext.commands

all_people = {
	510362684752134155: 'Rohan Gautam',					720643266542043207: 'Bhavesh Ramakrishnan Karthik',
	717717383854161960: 'Pratul Gupta',					720623253940469771: 'Aathreya Mahesh Doddi', 
	789478817407303710: 'Tusya Jadhav',					544940630585901067: 'Reedhav Gulati',
	706404780683165736: 'Amey Gupta',					785168253055533136: 'Ark Malhotra', 
	777772205706051585: 'Yatharth Khatter',				345163923525468160: 'Kunal Bhardwaj', 
	518697326357905431: 'Jai Bahl',						667311920013115392: 'Karan Ramrakhani', 
	521346083075522581: 'Arpan Yadav',					830894021093359616: 'Sehen Dey', 
	697336358422839376: 'Anany Ranjan',					518114721598144533: 'Devik Nangia', 
	756176842607558781: 'Kavya Gupta',					726089223647789216: 'Swayam Dhar Singh', 
	777763782449561611: 'Sparsh Bansal',				748386825609019433: 'Harshmeet Singh', 
	755818531047735327: 'Jeevaj Singh Dua',				700252568026087425: 'Mimansha Kumar', 
	851688429268107304: 'Mimansha Kumar (nitro)',		701653206706683937: 'Prisha Dubey', 
	604974534327664641: 'Myrah Saini',					842705005249298432: 'Anupriya Nayak', 
	800847942214352896: 'Diya Arora',					788387206821183509: 'Vanalika Konwar', 
	759428393086222426: 'Vidushi Adhikari',				829738333604937758: 'Ravina Rastogi', 
	829613182347116564: 'Kanak Raheja',					743001376082100244: 'Aryan Neighaban', 
	600679358473961495: 'Karan Gupta',					225169014375055360: 'Apaar Mathur', 
	475235078990069781: 'Arnav Gandhi',					760394192811327539: 'Dhruv Gupta (10th)', 
	758999173587795990: 'Ritwik Kapoor',				760151638681583636: 'Bornabh Priyom Konwar', 
	505980934475218953: 'Devansh Sharma',				503103172789665794: 'Saksham Jain', 
	443754358480306177: 'Sarthak Mangla',				330433865296642051: 'Lamaan', 
	852765605814992956: 'Aditya Maheshwari',			313215848049410048: 'Yohann', 
	839434512303652914: 'Yohann (nitro)',				464295598497988640: 'Soham Haldar', 
	756559867719974912: 'Soham Haldar (nitro)',			517354953614950400: 'Dhruva Ranjan Datta', 
	836864139640700939: 'Dhruva Ranjan Datta (nitro)',	750366001580998678: 'Dhruv Gupta (11th)', 
	684081901534707721: 'Ananya Satish',				756560990874894337: 'Some 11th grader...?', 
	155298026796220416: 'Joe...? 11th',					760334018372960266: 'Some 5th grader...?', 
	855860964565057547: 'Harivansh? 7th',				770699436993019956: 'Avi 7th',
	732901605271273473: 'Vishnu',						864568336528703529: "Manchan: Soham's bot",
	860874883844145163: "AmityBot: Apaar's bot",		864774091093180446: "RootBot: Ark's bot", 
	735457012493713418: "DRDbot: DRD's bot",			808252541468934187: "(Tic-Tac-Toe)³: Bhavesh's bot",
	863666028348309516: "GOD MOD: Bhavesh's bot"
}

def members_string(members: list[int]) -> str:
	return '\n'.join([f"<@{k}>: {v}" for k, v in all_people.items() if k in members])




'''

\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:
\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:
\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:

\:Cross_Horizontal__Left:\:Cross_Horizontal__Middle:\:Cross_Horizontal__Right:
\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:
\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:

\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:
\:Cross_Horizontal__Left:\:Cross_Horizontal__Middle:\:Cross_Horizontal__Right:
\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:

\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:
\:Cross__Plain:\:Cross__Plain:\:Cross__Plain:
\:Cross_Horizontal__Left::Cross_Horizontal__Middle:\:Cross_Horizontal__Right:

:Cross_Vertical__Top::Cross__Plain::Cross__Plain:
:Cross_Vertical__Middle::Cross__Plain::Cross__Plain:
:Cross_Vertical__Bottom::Cross__Plain::Cross__Plain:

:Cross__Plain::Cross_Vertical__Top::Cross__Plain:
:Cross__Plain::Cross_Vertical__Middle::Cross__Plain:
:Cross__Plain::Cross_Vertical__Bottom::Cross__Plain:

:Cross__Plain::Cross__Plain::Cross_Vertical__Top:
:Cross__Plain::Cross__Plain::Cross_Vertical__Middle:
:Cross__Plain::Cross__Plain::Cross_Vertical__Bottom:

:Cross_Diagonal_TLBR__TL::Cross__Plain::Cross__Plain:
:Cross__Plain::Cross_Diagonal_TLBR__Middle::Cross__Plain:
:Cross__Plain::Cross__Plain::Cross_Diagonal_TLBR__BR:

:Cross__Plain::Cross__Plain::Cross_Diagonal_TRBL__TR:
:Cross__Plain::Cross_Diagonal_TRBL__Middle::Cross__Plain:
:Cross_Diagonal_TRBL__BL::Cross__Plain::Cross__Plain:
	
'''