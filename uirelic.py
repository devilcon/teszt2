import app
import ui
import uiToolTip
import net
import player
import item
import mouseModule
import wndMgr
import snd
import localeInfo
import constInfo
import chat

class RelicWindow(ui.ScriptWindow):
	def __init__(self):
		self.isLoaded = 0
		self.tooltipItem = None
		self.SlotsBase = None
		self.helpToolTipButton = None
		self.isActivated = bool(getattr(constInfo, "RELIC_IS_ACTIVATED", False))
		ui.ScriptWindow.__init__(self)
		self.__LoadWindow()

	def Show(self):
		if not self.isLoaded:
			self.__LoadWindow()
		self.__RefreshToggleVisual()
		self.RefreshRelicSlots()
		ui.ScriptWindow.Show(self)

	def __LoadWindow(self):
		if self.isLoaded:
			return
		self.isLoaded = 1
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "uiscript/relicwindow.py")
		except:
			import exception
			exception.Abort("RelicWindow.LoadWindow")

		try:
			self.SlotsBase = self.GetChild("SlotsBase")
			titleBar = self.GetChild("TitleBar")
			titleBar.SetCloseEvent(ui.__mem_func__(self.Hide))
			self.tooltipItem = uiToolTip.ItemToolTip()

			self.helpToolTipButton = self.GetChild("Helptooltip")
			self.helpToolTip = self.helpToolTipButton
			self.activateButton = self.GetChild("activate")

			self.SlotsBase.SetSelectEmptySlotEvent(ui.__mem_func__(self.__OnSelectEmptySlot))
			self.SlotsBase.SetSelectItemSlotEvent(ui.__mem_func__(self.__OnSelectItemSlot))
			self.SlotsBase.SetUnselectItemSlotEvent(ui.__mem_func__(self.__OnUnEquipItem))
			self.SlotsBase.SetUseSlotEvent(ui.__mem_func__(self.__OnUnEquipItem))
			self.SlotsBase.SetOverInItemEvent(ui.__mem_func__(self.OverInItem))
			self.SlotsBase.SetOverOutItemEvent(ui.__mem_func__(self.OverOutItem))
			self.activateButton.SetToggleDownEvent(ui.__mem_func__(self.OnActivateToggleChanged))
			self.activateButton.SetToggleUpEvent(ui.__mem_func__(self.OnActivateToggleChanged))
			self.isActivated = bool(getattr(constInfo, "RELIC_IS_ACTIVATED", False))
			self.__RefreshToggleVisual()
			self.__BindEvent()
			self.RefreshRelicSlots()
			self.gaugeBoard = self.GetChild("GaugeBoard")
			self.gauges = [
				self.GetChild("Gauge1"),
				self.GetChild("Gauge2"),
				self.GetChild("Gauge3"),
				self.GetChild("Gauge4"),
			]
			for g in self.gauges:
				g.Hide()

			self._relicMaxTime = {}

		except:
			import exception
			exception.Abort("RelicWindow.BindObject")

	def __BindEvent(self):
		if self.helpToolTip:
			self.toolTipHelp = self.__CreateGameTypeToolTip(localeInfo.RELIC_WINDOW_TOOL_TIP, self.HELP_TOOLTIP_DICT)
			self.toolTipHelp.SetTop()
			self.helpToolTipButton.SetToolTipWindow(self.toolTipHelp)

	def __InventoryLocalSlotPosToGlobalSlotPos(self, window_type, local_slot_pos):
		if window_type == player.INVENTORY:
			return player.RELIC_EQUIPMENT_SLOT_START + local_slot_pos

	def RefreshRelicSlots(self):
		if not self.SlotsBase:
			return

		totalSlots = 0
		expiredSlots = 0

		getItemVnum = player.GetItemIndex
		setItemSlot = self.SlotsBase.SetItemSlot
		enableSlot  = self.SlotsBase.EnableSlot
		disableSlot = getattr(self.SlotsBase, "DisableSlot", None)
		coverSlot   = getattr(self.SlotsBase, "ActivateSlotCover", None)
		lockSlot    = getattr(self.SlotsBase, "LockSlot", None)
		activateSlot   = getattr(self.SlotsBase, "ActivateSlot", None)
		deactivateSlot = getattr(self.SlotsBase, "DeactivateSlot", None)

		for name in ("EQUIPMENT_RELIC_1", "EQUIPMENT_RELIC_2", "EQUIPMENT_RELIC_3", "EQUIPMENT_RELIC_4"):
			if not hasattr(item, name):
				continue

			slotID = getattr(item, name)
			vnum   = getItemVnum(slotID)
			setItemSlot(slotID, vnum, 0)
			enableSlot(slotID)

			if not vnum:
				if deactivateSlot:
					deactivateSlot(slotID)
				continue

			totalSlots += 1
			item.SelectItem(vnum)

			remain_time = 999
			for j in xrange(item.LIMIT_MAX_NUM):
				limitType, limitValue = item.GetLimit(j)
				if limitType == item.LIMIT_REAL_TIME:
					remain_time = player.GetItemMetinSocket(slotID, 0) - app.GetGlobalTimeStamp()
					break
				elif limitType == item.LIMIT_REAL_TIME_START_FIRST_USE:
					remain_time = player.GetItemMetinSocket(slotID, 0) - app.GetGlobalTimeStamp()
					break
				elif limitType == item.LIMIT_TIMER_BASED_ON_WEAR:
					remain_time = player.GetItemMetinSocket(slotID, 0)
					break

			if remain_time <= 0:
				if disableSlot:
					disableSlot(slotID)
				elif coverSlot:
					coverSlot(slotID)
				elif lockSlot:
					lockSlot(slotID)
				if deactivateSlot:
					deactivateSlot(slotID)

				expiredSlots += 1
			else:
				if getattr(self, "isActivated", False):
					if activateSlot:
						activateSlot(slotID)
				else:
					if deactivateSlot:
						deactivateSlot(slotID)

		self.SlotsBase.RefreshSlot()

		if totalSlots > 0 and expiredSlots == totalSlots and getattr(self, "isActivated", False):
			self.isActivated = False
			if hasattr(self, "activateButton") and self.activateButton:
				self.activateButton.SetUp()
			self.DeactivateRelic()

	def __UpdatePerRelicGauges(self):
		if not hasattr(self, "gauges"):
			return

		slotNames = ("EQUIPMENT_RELIC_1", "EQUIPMENT_RELIC_2", "EQUIPMENT_RELIC_3", "EQUIPMENT_RELIC_4")

		for idx, name in enumerate(slotNames):
			gauge = self.gauges[idx]
			if not hasattr(item, name):
				gauge.Hide()
				continue

			slotID = getattr(item, name)
			vnum = player.GetItemIndex(slotID)

			if not vnum:
				gauge.Hide()
				continue

			item.SelectItem(vnum)

			remain = None
			max_time = None
			has_limit = False

			for j in xrange(item.LIMIT_MAX_NUM):
				limitType, limitValue = item.GetLimit(j)
				if limitType == item.LIMIT_TIMER_BASED_ON_WEAR:
					cur = max(0, player.GetItemMetinSocket(slotID, 0))
					if slotID not in self._relicMaxTime or cur > self._relicMaxTime[slotID]:
						self._relicMaxTime[slotID] = cur
					remain = cur
					max_time = max(1, self._relicMaxTime.get(slotID, cur))
					has_limit = True
					break

				elif limitType in (item.LIMIT_REAL_TIME, item.LIMIT_REAL_TIME_START_FIRST_USE):
					expiry = player.GetItemMetinSocket(slotID, 0)
					remain = max(0, expiry - app.GetGlobalTimeStamp())
					max_time = max(1, int(limitValue))
					has_limit = True
					break

			if not has_limit:
				percent = 100.0
			else:
				percent = 0.0 if max_time <= 0 else min(100.0, max(0.0, (float(remain) / float(max_time)) * 100.0))

			if percent <= 0.0:
				gauge.Hide()
			elif percent >= 100.0:
				gauge.SetRenderingRect(0.0, 0.0, 0.0, 0.0)
				gauge.Show()
			else:
				frac = percent / 100.0
				gauge.SetRenderingRect(0.0, (frac - 1.0), 0.0, 0.0)
				gauge.Show()

	def __RefreshToggleVisual(self):
		if not self.activateButton:
			return
		try:
			if self.isActivated:
				if hasattr(self.activateButton, "Down"):
					self.activateButton.Down()
				elif hasattr(self.activateButton, "SetToggleDown"):
					self.activateButton.SetToggleDown()
			else:
				if hasattr(self.activateButton, "SetUp"):
					self.activateButton.SetUp()
				elif hasattr(self.activateButton, "SetToggleUp"):
					self.activateButton.SetToggleUp()
		except:
			pass

	def __CreateGameTypeToolTip(self, title, descList):
		tt = uiToolTip.ToolTip()
		tt.SetTitle(title)
		for desc in descList.itervalues():
			if desc == "[ENTER]":
				tt.AppendHorizontalLine()
			else:
				tt.AutoAppendTextLine(desc)
				tt.AppendSpace(1)
		tt.TextAlignHorizonalCenter()
		tt.SetTop()
		return tt

	HELP_TOOLTIP_DICT = {
		1: localeInfo.RELIC_WINDOW_TOOL_TIP_01,
		2: localeInfo.RELIC_WINDOW_TOOL_TIP_02,
		3: localeInfo.RELIC_WINDOW_TOOL_TIP_03,
		4: localeInfo.RELIC_WINDOW_TOOL_TIP_04,
		5: "[ENTER]",
		6: localeInfo.RELIC_WINDOW_TOOL_TIP_05,
		7: localeInfo.RELIC_WINDOW_TOOL_TIP_06,
		8: "[ENTER]",
		9: localeInfo.RELIC_WINDOW_TOOL_TIP_07,
		10: localeInfo.RELIC_WINDOW_TOOL_TIP_08,
		11: "[ENTER]",
		12: localeInfo.RELIC_WINDOW_TOOL_TIP_09,
		13: localeInfo.RELIC_WINDOW_TOOL_TIP_10,
		14: "[ENTER]",
		15: localeInfo.RELIC_WINDOW_TOOL_TIP_11,
		16: localeInfo.RELIC_WINDOW_TOOL_TIP_12,
	}

	def OnActivateToggleChanged(self):
		self.isActivated = not self.isActivated

		if self.isActivated:
			if self.__CanActivateRelic():
				net.SendChatPacket("/relic activate")
			else:
				self.isActivated = False
		else:
			net.SendChatPacket("/relic deactivate")

		self.__RefreshToggleVisual()
		self.RefreshRelicSlots()
		constInfo.RELIC_IS_ACTIVATED = self.isActivated

	def ActivateRelicByExtern(self):
		if self.isActivated:
			return
		self.isActivated = True
		if self.activateButton:
			if hasattr(self.activateButton, "Down"):
				self.activateButton.Down()
			elif hasattr(self.activateButton, "SetToggleDown"):
				self.activateButton.SetToggleDown()
		self.__RefreshToggleVisual()
		constInfo.RELIC_IS_ACTIVATED = True

	def DeactivateRelic(self):
		if not self.isActivated:
			return
		self.isActivated = False
		if self.activateButton:
			if hasattr(self.activateButton, "SetUp"):
				self.activateButton.SetUp()
			elif hasattr(self.activateButton, "SetToggleUp"):
				self.activateButton.SetToggleUp()
		self.__RefreshToggleVisual()
		constInfo.RELIC_IS_ACTIVATED = False

	def __CanActivateRelic(self):
		canActiveNum = 0
		for i in xrange(player.RELIC_EQUIPMENT_SLOT_COUNT):
			slotNumber = player.RELIC_EQUIPMENT_SLOT_START + i
			itemVnum = player.GetItemIndex(slotNumber)
			
			if itemVnum == 0:
				continue

			item.SelectItem(itemVnum)
			isNoLimit = True
			for j in xrange(item.LIMIT_MAX_NUM):
				limitType, limitValue = item.GetLimit(j)

				if limitType == item.LIMIT_TIMER_BASED_ON_WEAR:
					isNoLimit = False
					remain_time = player.GetItemMetinSocket(slotNumber, 0)
					if remain_time != 0:
						canActiveNum += 1
					break

			if isNoLimit:
				canActiveNum += 1

		return canActiveNum > 0

	def OnUpdate(self):
		if not self.IsShow():
			return
		self.RefreshRelicSlots()
		self.__UpdatePerRelicGauges()

	def __OnSelectEmptySlot(self, selectedSlotPos):
		if self.isActivated:
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.RELIC_WINDOW_CANNOT_CHANGE_WHILE_ACTIVE)
			return

		isAttached = mouseModule.mouseController.isAttached()
		
		if isAttached:
			attachedSlotPos = mouseModule.mouseController.GetAttachedSlotNumber()
			mouseModule.mouseController.DeattachObject()
			itemIndex = player.GetItemIndex(attachedSlotPos)
			item.SelectItem(itemIndex)
			itemType = item.GetItemType()
			
			if itemType == item.ITEM_TYPE_RELIC:
				net.SendItemUsePacket(attachedSlotPos)
				mouseModule.mouseController.DeattachObject()
				self.RefreshRelicSlots()
			else:
				chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.NEW_PET_SYSTEM_05)
				

	def __OnSelectItemSlot(self, itemSlotIndex):
		if self.isActivated:
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.RELIC_WINDOW_CANNOT_CHANGE_WHILE_ACTIVE)
			return
		if mouseModule.mouseController.isAttached():
			attachedSlotType = mouseModule.mouseController.GetAttachedType()
			attachedSlotPos = mouseModule.mouseController.GetAttachedSlotNumber()
			attachedItemVID = mouseModule.mouseController.GetAttachedItemIndex()

			if attachedSlotType in (
				player.SLOT_TYPE_INVENTORY,
				player.SLOT_TYPE_SKILL_BOOK_INVENTORY,
				player.SLOT_TYPE_UPGRADE_ITEMS_INVENTORY,
				player.SLOT_TYPE_STONE_INVENTORY,
				player.SLOT_TYPE_BOX_INVENTORY,
				player.SLOT_TYPE_EFSUN_INVENTORY,
				player.SLOT_TYPE_CICEK_INVENTORY,
			):
				net.SendItemUsePacket(attachedSlotPos)

			mouseModule.mouseController.DeattachObject()

		else:
			selectedItemVNum = player.GetItemIndex(itemSlotIndex)
			itemCount = player.GetItemCount(itemSlotIndex)

			if selectedItemVNum:
				mouseModule.mouseController.AttachObject(
					self, player.SLOT_TYPE_INVENTORY, itemSlotIndex, selectedItemVNum, itemCount
				)
				snd.PlaySound("sound/ui/pick.wav")

	def __OnUnEquipItem(self, selectedSlotPos):
		if self.isActivated:
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.RELIC_WINDOW_CANNOT_CHANGE_WHILE_ACTIVE)
			return
		net.SendItemUsePacket(selectedSlotPos)
		self.RefreshRelicSlots()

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

	def Hide(self):
		if self.tooltipItem:
			self.tooltipItem.HideToolTip()
		try:
			ui.ScriptWindow.Hide(self)   # <-- ne wndMgr.Hide(self.hWnd)
		except:
			pass
