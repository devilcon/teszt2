import ui
import wndMgr

class WorldBossRankingFullWindow(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)

		pyScrLoader = ui.PythonScriptLoader()
		pyScrLoader.LoadScriptFile(self, "uiscript/WorldBossRankingFullWindow.py")

		self.board = self.GetChild("EventBoard")
		self.menuArea = self.GetChild("RightMenu")

		self.rankLines = []
		self.nameLines = []
		self.damageLines = []

		for i in range(20):
			rankLine = ui.TextLine()
			rankLine.SetParent(self.menuArea)
			rankLine.SetPosition(10, 5 + i * 26)
			rankLine.SetText("")
			rankLine.Show()
			self.rankLines.append(rankLine)

			nameLine = ui.TextLine()
			nameLine.SetParent(self.menuArea)
			nameLine.SetPosition(80, 5 + i * 26)
			nameLine.SetText("")
			nameLine.Show()
			self.nameLines.append(nameLine)

			damageLine = ui.TextLine()
			damageLine.SetParent(self.menuArea)
			damageLine.SetPosition(170, 5 + i * 24)
			damageLine.SetText("")
			damageLine.Show()
			self.damageLines.append(damageLine)

		self.Hide()

	def UpdateRanking(self, ranking):
		for i in range(20):
			if i < len(ranking):
				entry = ranking[i]
				name = entry[0]
				dmg = entry[1]
				rank = entry[2]
				# self.rankLines[i].SetText("%d." % rank)
				self.nameLines[i].SetText("%s" % name)
				self.damageLines[i].SetText("%d" % dmg)
			else:
				self.rankLines[i].SetText("")
				self.nameLines[i].SetText("")
				self.damageLines[i].SetText("")

		# self.Show()

	def Destroy(self):
		for line in self.rankLines:
			line.Hide()
			line = None
		self.rankLines = []

		for line in self.nameLines:
			line.Hide()
			line = None
		self.nameLines = []

		for line in self.damageLines:
			line.Hide()
			line = None
		self.damageLines = []

		self.ClearDictionary()
		ui.ScriptWindow.Destroy(self)

	def OnPressEscapeKey(self):
		self.Hide()
		return True

	def Close(self):
		# self.Destroy()
		self.Hide()


rankingWindow = WorldBossRankingFullWindow()
