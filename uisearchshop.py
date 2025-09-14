import ui
import item
import skill
import grp
import localeInfo
import uiScriptLocale
import net
import shop
import uiCommon
import collections
import player
import app
import chat

ITEM_DICT = collections.OrderedDict(sorted(item.GetItemsInfo().items()))
SKILL_DICT = skill.GetSkillInfo()

for sk in SKILL_DICT.iteritems():
	ITEM_DICT.update({"%s %s" % (sk[0], localeInfo.TOOLTIP_SKILLBOOK_NAME) : [50300, sk[1]]})
	ITEM_DICT.update({"%s %s" % (sk[0], localeInfo.TOOLTIP_SKILL_FORGET_BOOK_NAME) : [70037, sk[1]]})

class SearchShopWindow(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)
		self.lastSearchTime = 0
		
	def __del__(self):
		ui.ScriptWindow.__del__(self)
	
	def LoadWindow(self):
		try:
			PythonScriptLoader = ui.PythonScriptLoader()
			PythonScriptLoader.LoadScriptFile(self, "uiscript/searchshop.py")
		except:
			import exception
			exception.Abort("SearchShopWindow.LoadWindow.LoadObject")
	
		try:
			GetObject = self.GetChild
			self.board = self.GetChild("Board")
			self.titleBar = self.GetChild("TitleBar")
			self.inputName = GetObject("InputName")
			self.searchButton = GetObject("SearchButton")
			self.inputPrice = GetObject("InputPrice")
			# self.sortButton = GetObject("SortButton")
			self.saveButton = GetObject("SaveButton")
			self.listButton = GetObject("ListButton")
			self.itemsBox = GetObject("ItemsBox")
			self.itemBarList = GetObject("ItemBarList")
			self.scrollBar = GetObject("ScrollBar")
			self.firstPage = GetObject("FirstButton")
			self.prevPage = GetObject("PrevButton")
			self.nextPage = GetObject("NextButton")
			self.lastPage = GetObject("LastButton")
			self.pageText = GetObject("PageText")
		except:
			import exception
			exception.Abort("SearchShopWindow.LoadWindow.BindObject")
		
		self.titleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		
		self.inputName.OnIMEUpdate = ui.__mem_func__(self.__OnNameUpdate)
		self.inputName.OnKillFocus = ui.__mem_func__(self.__HideResults)
		self.inputName.SAFE_SetReturnEvent(self.__SearchItem)
		self.searchButton.SetEvent(ui.__mem_func__(self.__SearchItem))
		self.inputPrice.SAFE_SetReturnEvent(self.__SearchItem)
		self.resultList = ListBoxWithBoard("TOP_MOST")
		self.resultList.SetPickAlways()
		self.resultList.SetParent(self)
		self.resultList.SetPosition(155, 74)
		self.resultList.SetEvent(ui.__mem_func__(self.__OnSelectResult))
		# self.sortButton.SetToggleDownEvent(lambda: self.__SortItems(-3))
		# self.sortButton.SetToggleUpEvent(lambda: self.__SortItems(-2))
		self.bookmarkWnd = SearchBookmarks(self)
		self.saveButton.SetEvent(ui.__mem_func__(self.__SaveSearch))
		self.listButton.SetEvent(ui.__mem_func__(self.__OpenSavedList))
		self.itemsBox.Hide()
		self.itemBarList.SetItemSize(700, 35)
		self.itemBarList.SetScrollBar(self.scrollBar)
		
		self.firstPage.SetEvent(lambda: self.RefreshItems(0))
		self.prevPage.SetEvent(lambda: self.RefreshItems(1))
		self.nextPage.SetEvent(lambda: self.RefreshItems(2))
		self.lastPage.SetEvent(lambda: self.RefreshItems(3))
		self.__SetPageButtons(False)
		
		self.currentPage = 0
		self.searchResults = None
		self.tooltip = None
		self.isDown = False
		
	def Open(self):
		self.__ClearItems()
		self.__SetSize(10)
		self.__SetPageButtons(False)
		self.Show()
		self.inputName.SetFocus()
		self.inputPrice.SetText("0")
	
	def SetToolTip(self, tooltip):
		self.tooltip = tooltip
		self.tooltip.Hide()
	
	def __OnNameUpdate(self):
		ui.EditLine.OnIMEUpdate(self.inputName)
		
		if len(self.inputName.GetText()) >= 3:
			self.__FindResults()
		else:
			self.resultList.Hide()
	
	def __FindResults(self):
		self.resultList.ClearItem()
		str = self.inputName.GetText().lower()
		
		count = 0
		for item in ITEM_DICT.iteritems():
			if str in item[0].lower():
				self.resultList.InsertItem(item[1], item[0])
				count += 1
				if count == 10:
					break
					
		self.resultList.SetSize(150 + 60, 18 * count)
		self.resultList.SetSize(150 + 60, 18 * count)
		self.resultList.LocateItem()
		self.resultList.Show() if count else self.resultList.Hide()
		
	def __HideResults(self):
		ui.EditLine.OnKillFocus(self.inputName)
		self.resultList.Hide()
		
	def __OnSelectResult(self):
		self.inputName.SetText(self.resultList.GetSelectedItemText())
		self.inputName.SetEndPosition()
		self.resultList.Hide()
		
	def __SearchItem(self):
		if self.lastSearchTime + 5 > app.GetTime():
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.SEARCH_SHOP_WAIT)
			return
		
		# self.sortButton.SetUp()
		shop.ClearSearchResults()
		self.resultList.Hide()
		
		if self.inputPrice.GetText() == "":
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.SEARCH_SHOP_PRICE_MIN)
			return
		
		if self.inputName.GetText() not in ITEM_DICT or self.inputName.GetText() == "":
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.SEARCH_SHOP_WRONG_NAME)
			return
		
		self.inputName.KillFocus()
		self.lastSearchTime = app.GetTime()
		
		item = ITEM_DICT.get(self.inputName.GetText(), 0)
		
		if isinstance(item, list):
			net.SendSearchShopPacket(item[0], int(self.inputPrice.GetText()), item[1])
		else:
			net.SendSearchShopPacket(item, int(self.inputPrice.GetText()))
		
		self.__SetSize(0)
		self.__SetPageButtons(False)
		
	def RefreshItems(self, arg = -1):
		self.__ClearItems()

		if arg == -1:
			self.searchResults = shop.GetSearchResults()
			import random
			random.shuffle(self.searchResults)  # random sorrend, nem ár szerint
		elif arg == -2:
			self.searchResults.sort(key=lambda x: x[3])  # ár szerint növekvő
		elif arg == -3:
			self.searchResults.sort(key=lambda x: x[3], reverse=True)  # ár szerint csökkenő

		mod = len(self.searchResults) / 15.0
		maxPages = int(mod + 1) if mod > int(mod) else int(mod)

		if arg == 0 or arg == -1:
			self.currentPage = 0
		elif arg == 1:
			if self.currentPage > 0:
				self.currentPage -= 1
		elif arg == 2:
			if self.currentPage < maxPages - 1:
				self.currentPage += 1
		elif arg == 3:
			self.currentPage = int(maxPages - 1)

		for item, x in zip(self.searchResults[15 * self.currentPage:], xrange(15)):
			itemBar = ItemBar(self.itemsBox)
			itemBar.SetItemInfo(item)
			itemBar.SetToolTip(self.tooltip)
			itemBar.SetBarColor(x % 2 == 0)
			self.itemBarList.AppendItem(itemBar)

		count = len(self.itemBarList.itemList)
		self.__SetSize(min(count, 10))
		self.__SetPageButtons(count > 0)
		self.pageText.SetText(str(self.currentPage + 1))

	def __SaveSearch(self):
		if self.inputName.GetText() in ITEM_DICT and self.inputName.GetText() != "":
			self.bookmarkWnd.Save(self.inputName.GetText())
		else:
			chat.AppendChat(chat.CHAT_TYPE_INFO, localeInfo.SEARCH_SHOP_WRONG_NAME)
			
	def __OpenSavedList(self):
		self.bookmarkWnd.Open()
	
	def __SetSize(self, count):
		self.SetSize(880, 500)
		self.board.SetSize(880, 500)
		self.itemsBox.SetSize(710, 375)
		self.scrollBar.SetScrollBarSize(460)
		self.itemsBox.Show()
		self.isDown = True
		
	def __ClearItems(self):
		for item in self.itemBarList.itemList:
			item.Destroy()
			item = None
			
		self.itemBarList.RemoveAllItems()
	
	def __SetPageButtons(self, show):
		self.firstPage.Show() if show else self.firstPage.Hide()
		self.prevPage.Show() if show else self.prevPage.Hide()
		self.nextPage.Show() if show else self.nextPage.Hide()
		self.lastPage.Show() if show else self.lastPage.Hide()
		self.pageText.Show() if show else self.pageText.Hide()

	def OnPressEscapeKey(self):
		self.Close()
		return True
	
	def OnRunMouseWheel(self, len):
		if len >= 0:
			self.scrollBar.OnUp()
		else:
			self.scrollBar.OnDown()
		return True
	
	def OnMoveWindow(self, x, y):
		self.bookmarkWnd.SetPosition(x + 520, y)
		self.bookmarkWnd.SetTop()
		
	def Close(self):
		self.inputName.KillFocus()
		self.inputPrice.KillFocus()
		self.bookmarkWnd.Hide()
		self.Hide()
	
	def Destroy(self):
		self.ClearDictionary()
		self.board = None
		self.itemsBox = None
		self.inputName = None
		self.searchButton = None
		self.inputPrice = None
		# self.sortButton = None
		self.bookmarkWnd.Destroy()
		self.bookmarkWnd = None
		self.saveButton = None
		self.listButton = None
		self.resultList = None
		self.__ClearItems()
		self.tooltip = None
		self.itemBarList = None
		self.scrollBar = None
		self.firstPage = None
		self.prevPage = None
		self.nextPage = None
		self.lastPage = None
		self.pageText = None

class ListBoxWithBoard(ui.ListBox):
	def __init__(self, layer):
		ui.ListBox.__init__(self, layer)
		self.BACKGROUND_COLOR = grp.GenerateColor(0.0, 0.0, 0.0, 1.0)
		self.DARK_COLOR = grp.GenerateColor(0.2, 0.2, 0.2, 1.0)
		
	def __del__(self):
		ui.ListBox.__del__(self)
		
	def OnRender(self):
		xRender, yRender = self.GetGlobalPosition()
		yRender -= self.TEMPORARY_PLACE
		widthRender = self.width
		heightRender = self.height + self.TEMPORARY_PLACE
		grp.SetColor(self.BACKGROUND_COLOR)
		grp.RenderBar(xRender, yRender, widthRender, heightRender)
		grp.SetColor(self.DARK_COLOR)
		grp.RenderLine(xRender, yRender, widthRender, 0)
		grp.RenderLine(xRender, yRender, 0, heightRender)
		grp.RenderLine(xRender, yRender+heightRender, widthRender, 0)
		grp.RenderLine(xRender+widthRender, yRender, 0, heightRender)

		ui.ListBox.OnRender(self)

class ItemBar(ui.Bar):
	def __init__(self, parent):
		ui.Bar.__init__(self)

		self.SetParent(parent)
		self.SetSize(460, 30)
		self.__Build()

		self.item = None
		self.isEven = True
		self.COLOR_1 = 0x801C0A0A  # sötétebb piros, 50% átlátszóság (alpha = 0x80)
		self.COLOR_NORMAL = 0x88406080  # közepesen átlátszó szürkéskék (alpha = 0x88)
		self.COLOR_HOVER = 0xCC6A84B0  # világosabb szürkéskék (alpha = 0xCC)
		self.COLOR_TEXT = 0xffBEB47D

	def __del__(self):
		ui.Bar.__del__(self)

	def __Build(self):
		self.itemName = ui.TextLine()
		self.itemName.SetParent(self)
		self.itemName.SetPosition(40, 9)
		self.itemName.Show()

		self.itemOwner = ui.MakeTextLine(self)
		self.itemOwner.SetPosition(5, 0)

		self.mailbox = ui.MakeButton(self, 0, 0, "", "ui/", "mailbox.tga", "mailbox_hov.tga", "mailbox_hov.tga")
		self.mailbox.SetEvent(lambda: player.OpenPrivateMessage(self.itemOwner.GetText()))

		self.itemPrice = ui.MakeTextLine(self)
		self.itemPrice.SetWindowHorizontalAlignRight()
		self.itemPrice.SetHorizontalAlignRight()
		self.itemPrice.SetPosition(200, 0)

		self.itemUnitPrice = ui.MakeTextLine(self)
		self.itemUnitPrice.SetWindowHorizontalAlignRight()
		self.itemUnitPrice.SetHorizontalAlignRight()
		self.itemUnitPrice.SetPosition(100, 0)

		self.tooltip = None

		self.buyQuestionDlg = uiCommon.QuestionDialog()
		self.buyQuestionDlg.SetText(uiScriptLocale.SEARCH_SHOP_BUY_CONFIGM)
		self.buyQuestionDlg.SetAcceptEvent(lambda: self.__BuyItem(True))
		self.buyQuestionDlg.SetCancelEvent(lambda: self.__BuyItem(False))
		
	def SetToolTip(self, tooltip):
		self.tooltip = tooltip
		self.tooltip.Hide()
	
	def SetItemInfo(self, Item):
		self.item = Item

		self.__SetItemName(Item[2], Item[6][0], Item[4])

		self.itemOwner.SetText(Item[1])
		w, h = self.itemOwner.GetTextSize()
		x, y = self.itemOwner.GetGlobalPosition()
		self.mailbox.SetPosition(x - 20 - w / 2, 10)
		self.itemPrice.SetText(localeInfo.NumberToMoneyString(Item[3]))

		unit_price = 0
		try:
			if Item[4] > 0:
				unit_price = Item[3] / Item[4]
		except:
			unit_price = 0
		self.itemUnitPrice.SetText("%s / db" % localeInfo.NumberToMoneyString(unit_price))
		self.itemUnitPrice.SetPackedFontColor(0xFF2dad6b)
		self.Show()

	def __SetItemName(self, vnum, index, count):
		skillName = ""
		itemName = ""
		
		if vnum == 50300 or vnum == 70037:
			skillName = skill.GetSkillName(index) + " "
			itemName = localeInfo.TOOLTIP_SKILLBOOK_NAME if vnum == 50300 else localeInfo.TOOLTIP_SKILL_FORGET_BOOK_NAME
		else:
			item.SelectItem(vnum)
			itemName = item.GetItemName()
			
		name = skillName + itemName
		if len(name) > 23:
			name = name[:20] + "..."
		self.itemName.SetText(("%d db " % count) + name)
		self.itemName.SetPackedFontColor(0xFFbeb47d)

	def __BuyItem(self, buy):
		self.buyQuestionDlg.Hide()

		if buy:
			net.SendSearchShopBuyPacket(self.item[0], self.item[9], self.item[3], self.item[5])
			self.item[8] = 1
			self.SetColor(self.COLOR_1)

	def SetBarColor(self, isEven):
		if self.item[8]:
			self.SetColor(self.COLOR_1)  # sold = piros
		else:
			self.SetColor(self.COLOR_NORMAL)

	def OnMouseOverIn(self):
		if self.item[8]:
			self.SetColor(self.COLOR_1)  # eladott marad piros
		else:
			self.SetColor(self.COLOR_HOVER)
		if not self.tooltip.IsShow():
			self.tooltip.ClearToolTip()
			self.tooltip.AddItemData(self.item[2], self.item[6], self.item[7])
			self.tooltip.Show()

	def OnMouseOverOut(self):
		if self.item[8]:
			self.SetColor(self.COLOR_1)
		else:
			self.SetColor(self.COLOR_NORMAL)
		self.tooltip.Hide()

	def OnMouseLeftButtonUp(self):
		self.buyQuestionDlg.Show()
		self.buyQuestionDlg.SetTop()

	def OnMouseRightButtonUp(self):
		net.SendSearchShopTargetPacket(self.item[0])

	def Destroy(self):
		self.itemName = None
		self.itemOwner = None
		self.itemPrice = None
		self.tooltip = None
		self.buyQuestionDlg = None
		self.mailbox = None

class Bookmark(ui.Bar):
	def __init__(self, parent, x, y, name, index):
		ui.Bar.__init__(self)
		self.SetParent(parent)
		self.parent = parent
		self.__Build(x, y, name, index)
		
	def __del__(self):
		ui.Bar.__del__(self)
	
	def __Build(self, x, y, name, index):
		self.SetSize(210, 20)
		self.SetPosition(x, y)
		# grp.SetColor(self.COLOR_6)
		
		self.text = ui.TextLine()
		self.text.SetParent(self)
		self.text.SetText(name)
		self.text.SetPosition(5, 3)
		self.text.Show()
		
		self.removeBtn = ui.MakeButton(self, 192, 3, "", "ui/", "delete.tga", "delete.tga", "delete.tga")
		self.removeBtn.SetEvent(lambda: self.text.SetText(uiScriptLocale.SEARCH_SHOP_BOOKMARK_EMPTY))
		self.removeBtn.Show()
		
		self.Show()

	def OnMouseLeftButtonUp(self):
		if self.text.GetText() != uiScriptLocale.SEARCH_SHOP_BOOKMARK_EMPTY:
			self.parent.mainWnd.inputName.SetText(self.text.GetText())
			self.parent.mainWnd.inputName.SetEndPosition()
		
	def Destroy(self):
		self.text = None
		self.removeBtn = None
	
class SearchBookmarks(ui.ScriptWindow):
	def __init__(self, wnd):
		ui.ScriptWindow.__init__(self)
		self.mainWnd = wnd
		self.__Build()
		
	def __del__(self):
		ui.ScriptWindow.__del__(self)
		
	def __Build(self):
		try:
			PythonScriptLoader = ui.PythonScriptLoader()
			PythonScriptLoader.LoadScriptFile(self, "uiscript/searchbookmarks.py")
		except:
			import exception
			exception.Abort("SearchBookmarks.LoadWindow.LoadObject")
		
		try:
			GetObject = self.GetChild
			self.titleBar = self.GetChild("TitleBar")
		except:
			import exception
			exception.Abort("SearchBookmarks.LoadWindow.BindObject")
		
		self.titleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		
		self.bookmarks = []
		
		for x in xrange(10):
			bookmark = Bookmark(self, 10, 21 * x + 31, uiScriptLocale.SEARCH_SHOP_BOOKMARK_EMPTY, x)
			self.bookmarks.append(bookmark)
		
		self.__SetBookmarks()
		
	def Open(self):
		self.Show()
	
	def __SetBookmarks(self):
		file = "shop/bookmark_list.txt"

		import os
		if not os.path.exists(os.path.dirname(file)):
			os.makedirs(os.path.dirname(file))

		try:
			f = open(file, "r")
		except IOError:
			f = open(file, "w+")

		lines = [line.rstrip('\n') for line in f]
		
		f.close()
		
		for line, bookmark in zip(lines, self.bookmarks):
			if bookmark.text.GetText() == uiScriptLocale.SEARCH_SHOP_BOOKMARK_EMPTY:
				bookmark.text.SetText(line)
		
	def Save(self, itemName):
		empty = False
		for bookmark in self.bookmarks:
			if bookmark.text.GetText() == uiScriptLocale.SEARCH_SHOP_BOOKMARK_EMPTY:
				bookmark.text.SetText(itemName)
				empty = True
				break
		
		if not empty:
			chat.AppendChat(chat.CHAT_TYPE_INFO, uiScriptLocale.SEARCH_SHOP_BOOKMARK_FULL)
		
	def __WriteBookmarks(self):
		file = "shop/bookmark_list.txt"
		f = open(file, "w")
		
		for bookmark in self.bookmarks:
			f.write("%s\n" % bookmark.text.GetText())
		
		f.close()
		
	def Close(self):
		self.Hide()
		
	def Destroy(self):
		self.ClearDictionary()
		self.__WriteBookmarks()
		self.titleBar = None
		for bookmark in self.bookmarks:
			bookmark.Destroy()
			bookmark = None
		self.bookmarks = None
		