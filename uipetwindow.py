import ui
import wndMgr
import chat
import localeInfo
import uiToolTip
import constInfo
import item
import mouseModule
import net
import player
import app
import uipetwindowmini
import uiAttachMetin

SKILL_MAX_NUM = [200, 201, 202, 203, 204, 205, 206, 207, 208, 209]

SKILL_MAX_LEVEL = {
	200: 20,
	201: 15,
	202: 15,
	203: 12,
	204: 12,
	205: 12,
	206: 12,
	207: 15,
	208: 15,
	209: 20,
}

class UiPetWindow(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)

		self.petSummoned = 0
		self.curExp = 0
		self.reqExp = 0
		self.alignmentPoints = 0

		self.skillsLevel = {}
		self.skillsValue = {}

		self.petExpWindow = uipetwindowmini.PetExpWindow()

	def Clear(self):
		self.petSummoned = 0
		self.curExp = 0
		self.reqExp = 0
		self.alignmentPoints = 0
		self.skillsLevel = {}
		self.skillsValue = {}
		self.petExpWindow.Hide()

	def Close(self):
		wndMgr.Hide(self.hWnd)
		# self.petExpWindow.Hide()

	def OnPressEscapeKey(self):
		self.Close()
		return True

	def OnPressExitKey(self):
		self.Close()
		return True

	def LoadWindow(self):
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "uiscript/petwindow.py")
		except:
			import exception
			exception.Abort("UiPetWindow.LoadWindow")

		try:
			self.Board = self.GetChild("Board")
			self.NameValue = self.GetChild("NameValue")
			self.LevelValue = self.GetChild("LevelValue")
			self.PercentValue = self.GetChild("PercentValue")
			self.ExperienceValue = self.GetChild("ExperienceValue")
			self.RequiredExperienceValue = self.GetChild("RequiredExperienceValue")
			self.SkillFrameText = self.GetChild("SkillFrameText")
			self.SkillSlots = self.GetChild("SkillSlots")
			self.SlotsBase = self.GetChild("SlotsBase")
			self.BonusText = self.GetChild("BonusText")
			self.BonusText2 = self.GetChild("BonusText2")
			self.BonusText3 = self.GetChild("BonusText3")
			self.BonusPerText = self.GetChild("BonusPerText")
			self.BonusPerText1 = self.GetChild("BonusPerText1")
			self.BonusPerText2 = self.GetChild("BonusPerText2")
		except:
			import exception
			exception.Abort("UiPetWindowElements.LoadWindow")

		self.GetChild("TitleBar").SetCloseEvent(ui.__mem_func__(self.Close))

		self.SkillSlots.SetOverInItemEvent(ui.__mem_func__(self.OverInSkillItem))
		self.SkillSlots.SetOverOutItemEvent(ui.__mem_func__(self.OverOutSkillItem))

		self.SlotsBase.SetSelectEmptySlotEvent(ui.__mem_func__(self.__OnSelectEmptySlot))
		self.SlotsBase.SetUnselectItemSlotEvent(ui.__mem_func__(self.__OnUnEquipItem))
		self.SlotsBase.SetUseSlotEvent(ui.__mem_func__(self.__OnUnEquipItem))
		self.SlotsBase.SetOverInItemEvent(ui.__mem_func__(self.OverInItem))
		self.SlotsBase.SetOverOutItemEvent(ui.__mem_func__(self.OverOutItem))

		self.toolTipSkill = uiToolTip.SkillToolTip()
		self.tooltipItem = uiToolTip.ItemToolTip()
		self.tooltipItem.HideToolTip()

		self.CreateSkillSlots()

	def UpdateBonusTexts(self):
		itemSlot = item.EQUIPMENT_PET

		if player.GetItemIndex(itemSlot) == 0:
			self.BonusText.SetText("0")
			self.BonusText2.SetText("0")
			self.BonusText3.SetText("0")
			return

		pet_level = player.GetItemMetinSocket(itemSlot, 2)
		socket3 = player.GetItemMetinSocket(itemSlot, 3)
		socket4 = player.GetItemMetinSocket(itemSlot, 4)
		socket5 = player.GetItemMetinSocket(itemSlot, 5)

		info1 = float(socket3) / pet_level if pet_level > 1 else 1
		info2 = float(socket4) / pet_level if pet_level > 1 else 1
		info3 = float(socket5) / pet_level if pet_level > 1 else 1

		self.BonusText.SetText("+%d" % socket3)
		self.BonusText2.SetText("+%d" % socket4)
		self.BonusText3.SetText("+%d" % socket5)
		self.BonusPerText.SetText("%.1f / szint" % info1)
		self.BonusPerText1.SetText("%.1f / szint" % info2)
		self.BonusPerText2.SetText("%.1f / szint" % info3)

	def GetPetName(self, petVnum):
		petNames = {
			34001: "Tûzfõnix",
			34002: "Jégfõnix",
			34003: "Bambi",
		}
		return petNames.get(petVnum, str(petVnum))

	def CreateSkillSlots(self):
		for i in xrange(len(SKILL_MAX_NUM)):
			self.SkillSlots.SetSkillSlot(i, SKILL_MAX_NUM[i], 0)
		self.SkillSlots.RefreshSlot()

	def OverInSkillItem(self, slotPos):
		if slotPos < len(SKILL_MAX_NUM):
			skillIndex = SKILL_MAX_NUM[slotPos]
			skillLevel = self.skillsLevel.get(slotPos, 0)

			if skillLevel >= 40:
				skillGrade = 3
			elif skillLevel >= 30:
				skillGrade = 2
			elif skillLevel >= 20:
				skillGrade = 1
			else:
				skillGrade = 0

			self.toolTipSkill.SetSkillNew(slotPos, skillIndex, skillGrade, skillLevel)

	def OverOutSkillItem(self):
		if self.toolTipSkill:
			self.toolTipSkill.HideToolTip()

	def __OnSelectEmptySlot(self, selectedSlotPos):
		isAttached = mouseModule.mouseController.isAttached()
		
		if isAttached:
			attachedSlotPos = mouseModule.mouseController.GetAttachedSlotNumber()
			mouseModule.mouseController.DeattachObject()
			itemIndex = player.GetItemIndex(attachedSlotPos)
			item.SelectItem(itemIndex)
			itemType = item.GetItemType()
			
			if itemType == item.ITEM_TYPE_PET_EXP or itemType == item.ITEM_TYPE_PET_SKIN or itemType == item.ITEM_TYPE_PET_BELT:
				net.SendItemUsePacket(attachedSlotPos)
				mouseModule.mouseController.DeattachObject()
			else:
				chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.NEW_PET_SYSTEM_05)
				
	def __OnUnEquipItem(self, selectedSlotPos):
		net.SendItemUsePacket(selectedSlotPos)

	def OverInItem(self, selectedSlotPos):
		itemVnum = player.GetItemIndex(selectedSlotPos)
		metinSlots = [player.GetItemMetinSocket(selectedSlotPos, i) for i in xrange(player.METIN_SOCKET_MAX_NUM)]
		attrSlots = [player.GetItemAttribute(selectedSlotPos, i) for i in xrange(player.ATTRIBUTE_SLOT_MAX_NUM)]

		self.tooltipItem.ClearToolTip()
		self.tooltipItem.AddItemData(itemVnum, metinSlots, attrSlots)
		self.tooltipItem.ShowToolTip()

		if self.tooltipItem:
			self.tooltipItem.ShowToolTip()

	def OverOutItem(self):
		if self.tooltipItem:
			self.tooltipItem.HideToolTip()

	def UpdateWindow(self, data):
		receivedData = data.split("|")

		if receivedData[0] == "ALL":
			self.petSummoned = int(receivedData[1])
			self.petVnum = self.GetPetName(int(receivedData[2]))
			constInfo.petInformation["Level"] = int(receivedData[3])
			self.curExp = int(receivedData[4])
			self.reqExp = int(receivedData[5]) if int(receivedData[5]) > 0 else self.reqExp
			self.alignmentPoints = int(receivedData[6])

			self.SkillFrameText.SetText(localeInfo.NEW_PET_SYSTEM_04 % self.alignmentPoints)
			self.NameValue.SetText("%s" % self.petVnum)

		if receivedData[0] == "SKILL_LEVEL":
			for i in xrange(0, 10):
				self.SkillSlots.SetSkillSlot(i, SKILL_MAX_NUM[i], 0)
				level = int(receivedData[1 + i])

				if level == 40:
					self.SkillSlots.SetSlotCountNew(i, 3, level)
				elif 30 <= level <= 39:
					self.SkillSlots.SetSlotCountNew(i, 2, level - 29)
				elif 20 <= level <= 29:
					self.SkillSlots.SetSlotCountNew(i, 1, level - 19)
				else:
					self.SkillSlots.SetSlotCountNew(i, 0, level)

				self.skillsLevel[i] = level

		if receivedData[0] == "EXP":
			self.curExp = int(receivedData[1])

		if receivedData[0] == "LEVEL":
			constInfo.petInformation["Level"] = int(receivedData[1])
			self.curExp = int(receivedData[2])
			self.reqExp = int(receivedData[3])

		if receivedData[0] == "ALIGNMENT":
			self.alignmentPoints = int(receivedData[1])

		if self.petSummoned:
			self.petExpWindow.UpdateExpValues(
				constInfo.petInformation["Level"],
				self.curExp,
				self.reqExp
			)
			self.petExpWindow.Show()
		else:
			self.petExpWindow.Hide()

	def OnUpdate(self):
		percent = (self.curExp * 100) / max(1, self.reqExp)
		self.LevelValue.SetText("%s / 60" % constInfo.petInformation["Level"])
		self.PercentValue.SetText("%d%%" % percent)
		self.ExperienceValue.SetText("%s" % self.curExp)
		self.RequiredExperienceValue.SetText("%s" % self.reqExp)
		self.SkillFrameText.SetText(localeInfo.NEW_PET_SYSTEM_04 % self.alignmentPoints)

		getItemVNum=player.GetItemIndex
		getItemCount=player.GetItemCount
		setItemVNum=self.SlotsBase.SetItemSlot

		for i in xrange(player.EQUIPMENT_PAGE_COUNT):
			slotNumber = player.EQUIPMENT_SLOT_START + i
			setItemVNum(slotNumber, getItemVNum(slotNumber), 0)
			
		if app.ENABLE_NEW_EQUIPMENT_SYSTEM:
			for i in xrange(player.NEW_EQUIPMENT_SLOT_COUNT):
				slotNumber = player.NEW_EQUIPMENT_SLOT_START + i
				setItemVNum(slotNumber, getItemVNum(slotNumber), 0)

		if self.petSummoned:
			self.petExpWindow.OnUpdate()
		else:
			self.petExpWindow.Hide()

		self.UpdateBonusTexts()

	def Show(self):
		if self.petSummoned == 0:
			self.petExpWindow.Hide()
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.NEW_PET_SYSTEM_00)
			return
		else:
			self.petExpWindow.Show()
		wndMgr.Show(self.hWnd)
