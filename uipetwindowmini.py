import ui
import uiToolTip
import wndMgr
import chat
import localeInfo
import constInfo
import item
import mouseModule
import uiAttachMetin
import net
import player
import app

class PetExpWindow(ui.ScriptWindow):
	class TextToolTip(ui.Window):
		def __init__(self):
			ui.Window.__init__(self, "TOP_MOST")
			textLine = ui.TextLine()
			textLine.SetParent(self)
			textLine.SetHorizontalAlignLeft()
			textLine.SetOutline()
			textLine.Show()
			self.textLine = textLine

		def __del__(self):
			ui.Window.__del__(self)

		def SetText(self, text):
			self.textLine.SetText(text)

		def OnRender(self):
			(mouseX, mouseY) = wndMgr.GetMousePosition()
			self.textLine.SetPosition(mouseX, mouseY - 20)

	def __init__(self):
		ui.ScriptWindow.__init__(self)

		pyScrLoader = ui.PythonScriptLoader()
		pyScrLoader.LoadScriptFile(self, "uiscript/petexpwindow.py")

		self.expwind1 = self.GetChild("GaugeBoard")
		self.LevelText = self.GetChild("LevelText")
		self.PrecentText = self.GetChild("PrecentText")

		self.gauges = [
			self.GetChild("Gauge1"),
			self.GetChild("Gauge2"),
			self.GetChild("Gauge3"),
			self.GetChild("Gauge4")
		]

		for gauge in self.gauges:
			gauge.Hide()

		self.level = 0
		self.curExp = 0
		self.maxExp = 1
		self.lastPercent = 0

		self.tooltipexp = []
		for i in range(4):
			self.tooltipexp.append(self.TextToolTip())
			self.tooltipexp[i].Hide()

		self.Hide()

	def UpdateExpValues(self, level, curExp, maxExp):
		self.level = level
		self.curExp = curExp
		self.maxExp = max(maxExp, 1)

	def OnUpdate(self):
		if not self.IsShow():
			return

		percent = 0
		if self.maxExp > 0:
			percent = float(self.curExp) / float(self.maxExp) * 100
		percent = min(percent, 100)

		self.lastPercent = percent

		self.LevelText.SetText("Szint: %d" % self.level)
		self.PrecentText.SetText("%d%%" % percent)

		curExp = min(self.curExp, self.maxExp)
		curExp = max(curExp, 0)

		quarterExp = self.maxExp / 4
		fullCount = 0
		if quarterExp > 0:
			fullCount = min(4, curExp // quarterExp)

		for gauge in self.gauges:
			gauge.Hide()

		for i in range(int(fullCount)):
			self.gauges[i].SetRenderingRect(0.0, 0.0, 0.0, 0.0)
			self.gauges[i].Show()

		if quarterExp > 0 and fullCount < 4:
			percentQuarter = float(curExp % quarterExp) / quarterExp - 1.0
			self.gauges[int(fullCount)].SetRenderingRect(0.0, percentQuarter, 0.0, 0.0)
			self.gauges[int(fullCount)].Show()

		# Tooltip szöveg
		self.tooltipexp[0].SetText(
			"%s: %d / %d (%.2f%%)" % (localeInfo.TASKBAR_EXP, curExp, self.maxExp, percent)
		)

		# Mutat / elrejt
		(mx, my) = wndMgr.GetMousePosition()
		(x, y) = self.expwind1.GetGlobalPosition()
		w = self.expwind1.GetWidth()
		h = self.expwind1.GetHeight()

		if x <= mx <= x + w and y <= my <= y + h:
			for tooltip in self.tooltipexp:
				tooltip.Show()
		else:
			for tooltip in self.tooltipexp:
				tooltip.Hide()

