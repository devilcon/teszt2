import uiScriptLocale

BUTTON_ROOT = "d:/ymir work/ui/public/"

window = {
	"name" : "ExtendedInventoryWindow",
	"x" : SCREEN_WIDTH / 2,
	"y" : SCREEN_HEIGHT / 2 - 250,
	"style" : ("movable", "animate", "float",),
	"width" : 176,
	"height" : 395+10+20-17+45,  # Ablak magasság növelve
	"children" :
	(
		{
			"name" : "board",
			"type" : "thinboard",
			"x" : 0,
			"y" : 0,
			"width" : 176,
			"height" : 395+10+20-17+45,  # Ablak magasság növelve
			"children" :
			(
				## Title
				{
					"name" : "TitleBar",
					"type" : "titlebar",
					"style" : ("attach",),
					"x" : 8,
					"y" : 7,
					"width" : 161,
					"color" : "yellow",
					"children" :
					(
						{ "name":"TitleName", "type":"text", "x":77, "y":3, "text":uiScriptLocale.EXTENDED_INVENTORY_TITLE, "text_horizontal_align":"center" },
					),
				},
				
				## Item Slot
				{
					"name" : "ItemSlot",
					"type" : "grid_table",
					"x" : 8,
					"y" : 35,
					"start_index" : 0,
					"x_count" : 5,
					"y_count" : 9,
					"x_step" : 32,
					"y_step" : 32,
					"image" : "d:/ymir work/ui/public/Slot_Base.sub"
				},
				
				## Inventory Tabs (Maradnak eredeti pozíciójukon)
				{
					"name" : "Inventory_Tab_01",
					"type" : "radio_button",
					"x" : 10,
					"y" : 328,
					"default_image" : "d:/ymir work/ui/game/windows/tab_button_middle_01.sub",
					"over_image" : "d:/ymir work/ui/game/windows/tab_button_middle_02.sub",
					"down_image" : "d:/ymir work/ui/game/windows/tab_button_middle_03.sub",
					"tooltip_text" : uiScriptLocale.INVENTORY_PAGE_BUTTON_TOOLTIP_1,
					"children" :
					(
						{
							"name" : "Inventory_Tab_01_Print",
							"type" : "text",
							"x" : 0,
							"y" : 0,
							"all_align" : "center",
							"text" : "I",
						},
					),
				},
				{
					"name" : "Inventory_Tab_02",
					"type" : "radio_button",
					"x" : 10 + 52,
					"y" : 328,
					"default_image" : "d:/ymir work/ui/game/windows/tab_button_middle_01.sub",
					"over_image" : "d:/ymir work/ui/game/windows/tab_button_middle_02.sub",
					"down_image" : "d:/ymir work/ui/game/windows/tab_button_middle_03.sub",
					"tooltip_text" : uiScriptLocale.INVENTORY_PAGE_BUTTON_TOOLTIP_2,
					"children" :
					(
						{
							"name" : "Inventory_Tab_02_Print",
							"type" : "text",
							"x" : 0,
							"y" : 0,
							"all_align" : "center",
							"text" : "II",
						},
					),
				},
				{
					"name" : "Inventory_Tab_03",
					"type" : "radio_button",
					"x" : 10 + 104,
					"y" : 328,
					"default_image" : "d:/ymir work/ui/game/windows/tab_button_middle_01.sub",
					"over_image" : "d:/ymir work/ui/game/windows/tab_button_middle_02.sub",
					"down_image" : "d:/ymir work/ui/game/windows/tab_button_middle_03.sub",
					"tooltip_text" : uiScriptLocale.INVENTORY_PAGE_BUTTON_TOOLTIP_3,
					"children" :
					(
						{
							"name" : "Inventory_Tab_03_Print",
							"type" : "text",
							"x" : 0,
							"y" : 0,
							"all_align" : "center",
							"text" : "III",
						},
					),
				},

				## Buttons - First Row
				{
					"name" : "SkillBookButton",
					"type" : "radio_button",
					"x" : 20,
					"y" : 352,  # 360 pixellel lejjebb
					"tooltip_text" : uiScriptLocale.SKILL_BOOK_INVENTORY,
					"default_image" : "d:/ymir work/ui/specinv/default/13_normal.png",
					"over_image" : "d:/ymir work/ui/specinv/over/13_hover.png",
					"down_image" : "d:/ymir work/ui/specinv/down/13_down.png",
				},
				{
					"name" : "UpgradeItemsButton",
					"type" : "radio_button",
					"x" : 20 + 52,
					"y" : 352,  # 360 pixellel lejjebb
					"tooltip_text" : uiScriptLocale.UPGRADE_ITEMS_INVENTORY,
					"default_image" : "d:/ymir work/ui/specinv/default/41_normal.png",
					"over_image" : "d:/ymir work/ui/specinv/over/41_hover.png",
					"down_image" : "d:/ymir work/ui/specinv/down/41_down.png",
				},
				{
					"name" : "StoneButton",
					"type" : "radio_button",
					"x" : 20 + 104,
					"y" : 352,  # 360 pixellel lejjebb
					"tooltip_text" : uiScriptLocale.UPGRADE_STONE_INVENTORY,
					"default_image" : "d:/ymir work/ui/specinv/default/19_normal.png",
					"over_image" : "d:/ymir work/ui/specinv/over/19_hover.png",
					"down_image" : "d:/ymir work/ui/specinv/down/19_down.png",
				},

				## Buttons - Second Row
				{
					"name" : "BoxButton",
					"type" : "radio_button",
					"x" : 20,
					"y" : 360 + 28,  
					"tooltip_text" : uiScriptLocale.UPGRADE_BOX_INVENTORY,
					"default_image" : "d:/ymir work/ui/specinv/default/18_normal.png",
					"over_image" : "d:/ymir work/ui/specinv/over/18_hover.png",
					"down_image" : "d:/ymir work/ui/specinv/down/18_down.png",
				},
				{
					"name" : "EfsunButton",
					"type" : "radio_button",
					"x" : 20 + 52,
					"y" : 360 + 28,  
					"tooltip_text" : uiScriptLocale.UPGRADE_EFSUN_INVENTORY,
					"default_image" : "d:/ymir work/ui/specinv/default/08_normal.png",
					"over_image" : "d:/ymir work/ui/specinv/over/08_hover.png",
					"down_image" : "d:/ymir work/ui/specinv/down/08_down.png",
				},
				{
					"name" : "CicekButton",
					"type" : "radio_button",
					"x" : 20 + 104,
					"y" : 360 + 28,  
					"tooltip_text" : uiScriptLocale.UPGRADE_CICEK_INVENTORY,
					"default_image" : "d:/ymir work/ui/specinv/default/37_normal.png",
					"over_image" : "d:/ymir work/ui/specinv/over/37_hover.png",
					"down_image" : "d:/ymir work/ui/specinv/down/37_down.png",
				},

				{
					"name" : "MalzemeDeposuInfo",
					"type" : "button",

					"x" : 132,
					"y" : 8,

					"default_image" : "d:/ymir work/ui/pattern/q_mark_01.tga",
					"over_image" : "d:/ymir work/ui/pattern/q_mark_02.tga",
					"down_image" : "d:/ymir work/ui/pattern/q_mark_01.tga",
				},
			),
		},
	),
}