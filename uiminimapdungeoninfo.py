import os
import ui
import app
import uiScriptLocale

class MiniMapDungeonInfo(ui.ScriptWindow):
	def __init__(self):
		self.gauge_type = 0
		self.rotateGaugeSpace = [ 20, 160]
		self.startTime = -1
		self.endTime = -1
		sliderString = None
		
		ui.ScriptWindow.__init__(self)
		self.__LoadWindow()

	def __del__(self):
		self.gauge_type = 0
		self.startTime = -1
		self.endTime = -1
		sliderString = None
		ui.ScriptWindow.__del__(self)

	def Show(self):
		self.GetChild("BaseBoard").Show()
		ui.ScriptWindow.Show(self)
			
	def Close(self):
		self.Hide()
	
	def Destroy(self):
		self.Hide()
		self.ClearDictionary()
		
	def __LoadWindow(self):
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "uiscript/minimapdungeoninfo.py")
		except:
			import exception
			exception.Abort("MiniMapDungeonInfo.LoadWindow.LoadObject")
			
		try:
			self.GetChild("BaseBoard").Hide()
			
			self.slideText = ui.TextSlide()
			self.slideText.SetParent(self.GetChild("SlideTextWindow"))
			self.slideText.SetPosition(0, 0)
			self.slideText.Show()
			
		except:
			import exception
			exception.Abort("MiniMapDungeonInfo.LoadWindow.BindObject")

	def SetStage(self, cur_stage, max_stage):
		self.GetChild("StageText").SetText("E%d" % cur_stage)
		stage_perc = 140 * (float(cur_stage) / float(max_stage))
		self.GetChild("RotateGauge").SetRotation(20 + int(stage_perc))
			
	def SetGauge(self, gauge_type, value1, value2):
		self.gauge_type = gauge_type
		
		if self.gauge_type == 0:
			self.GetChild("CountText").SetText("")
			self.GetChild("CountGauge").SetPercentage(0, 100)

		if self.gauge_type == 1:
			self.GetChild("CountText").SetText("%d / %d" % (value1, value2))
			self.GetChild("CountGauge").SetPercentage(value1, value2)
			
		if self.gauge_type == 2:
			self.startTime = app.GetGlobalTimeStamp()
			self.endTime = app.GetGlobalTimeStamp() + value1
		
	def SetNotice(self, notice):
		self.slideText.SetText(notice, self.GetChild("SlideTextWindow").GetWidth() -1, "right")
		self.slideText.Show()

	def SecondToHM(self, time):
		second = int(time % 60)
		minute = int((time / 60) % 60)
		hour = int((time / 60) / 60) % 24

		return "%dMin. %dSec." % (minute, second)		
		
	def OnUpdate(self):
		if self.gauge_type == 2 and self.endTime != -1:
			remaining = self.endTime - app.GetGlobalTimeStamp()
			self.GetChild("CountText").SetText(self.SecondToHM(remaining))
			self.GetChild("CountGauge").SetPercentageEx(self.endTime, app.GetGlobalTimeStamp(), self.startTime)
			
