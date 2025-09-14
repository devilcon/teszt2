import ui
import wndMgr
import player

BOSS_DAMAGE_DICT = {}  # { pid: (name, damage) }

def AddBossDamage(pid, name, damage):
	global BOSS_DAMAGE_DICT
	BOSS_DAMAGE_DICT[pid] = (name, damage)

def ClearBossDamageDict():
	global BOSS_DAMAGE_DICT
	BOSS_DAMAGE_DICT = {}

def GetBossDamageDictSorted():
	global BOSS_DAMAGE_DICT
	return sorted([(pid, name, dmg) for pid, (name, dmg) in BOSS_DAMAGE_DICT.items()],
				  key=lambda x: x[2], reverse=True)

class WorldBossRankingWindow(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)

		pyScrLoader = ui.PythonScriptLoader()
		pyScrLoader.LoadScriptFile(self, "uiscript/WorldBossRankingWindow.py")

		self.board = self.GetChild("ContentBoard")

		self.rankLines = []
		self.nameLines = []
		self.damageLines = []

		for i in range(10):
			rankLine = ui.TextLine()
			rankLine.SetParent(self.board)
			rankLine.SetPosition(35, 20 + i * 18)
			rankLine.SetText("")
			rankLine.Show()
			self.rankLines.append(rankLine)

			nameLine = ui.TextLine()
			nameLine.SetParent(self.board)
			nameLine.SetPosition(80, 20 + i * 18)
			nameLine.SetText("")
			nameLine.Show()
			self.nameLines.append(nameLine)

			damageLine = ui.TextLine()
			damageLine.SetParent(self.board)
			damageLine.SetPosition(135, 20 + i * 18)
			damageLine.SetText("")
			damageLine.Show()
			self.damageLines.append(damageLine)

		self.Hide()

	def UpdateRankingFromDict(self):
		ranking = GetBossDamageDictSorted()

		for i in range(10):
			if i < len(ranking):
				pid, name, dmg = ranking[i]
				self.rankLines[i].SetText("%d." % (i + 1))
				self.nameLines[i].SetText("%s" % name)
				self.damageLines[i].SetText("%d" % dmg)
			else:
				self.rankLines[i].SetText("")
				self.nameLines[i].SetText("")
				self.damageLines[i].SetText("")

		self.Show()

	def OnUpdate(self):
		self.UpdateRankingFromDict()

rankingWindow = WorldBossRankingWindow()
