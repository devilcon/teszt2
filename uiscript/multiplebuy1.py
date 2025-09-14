import uiScriptLocale
import localeInfo

window = {
	"name" : "PickItemDialog",
	"x" : SCREEN_WIDTH -750 ,
	"y" : SCREEN_HEIGHT -450 ,
	"style" : ("movable", "float", "animate", ),
	"width" : 170,
	"height" : 120,
	"children" :
	(
		{
			"name" : "board",
			"type" : "thinboard",
			"x" : 0,
			"y" : 0,
			"width" : 170,
			"height" : 120,
			"title" : localeInfo.PICK_ITEM_TITLE2,
			"children" :
			(
				{
					"name" : "TitleBar",
					"type" : "titlebar",
					"style" : ("attach",),

					"x" : 0,
					"y" : 0,

					"width" : 170,

					"children" :
					(
						{
							"name" : "TitleName",
							"type" : "text",
							"text" : localeInfo.PICK_ITEM_TITLE2,
							"horizontal_align" : "center",
							"text_horizontal_align" : "center",
							"x" : 0,
							"y" : 3,
						},
					),
				},
				## Money Slot
				{
					"name" : "money_slot",
					"type" : "image",
					"x" : 40,
					"y" : 40,
					"image" : "d:/ymir work/ui/public/Parameter_Slot_02.sub",
					"children" :
					(
						{
							"name" : "money_value",
							"type" : "editline",
							"x" : 3,
							"y" : 2,
							"width" : 60,
							"height" : 18,
							"input_limit" : 4,
							"only_number" : 0,
							"text" : "1",
						},
						{
							"name" : "max_value",
							"type" : "text",
							"x" : 63,
							"y" : 3,
							"text" : "/ 2000",
						},
					),
				},
				## Item price bg
				{
					"name" : "item_price_bg",
					"type" : "image",
					"x" : 20,
					"y" : 65,
					"image":"d:/ymir work/ui/public/parameter_slot_05.sub",
				},
				## Item price
				{
					"name" : "item_price",
					"type" : "image",
					"x" : 20,
					"y" : 66,
					"image":"d:/ymir work/ui/game/windows/money_icon.sub",
					"children" :
					(
						{
							"name" : "item_price_text",
							"type" : "text",
							"x" : 23,
							"y" : 1,
							"text" : "2.000.000.000.000 Yang",
						},
					),
				},
				## Button
				{
					"name" : "accept_button",
					"type" : "button",
					"x" : 170/2 - 61 - 5,
					"y" : 90,
					"text" : uiScriptLocale.OK,
					"default_image" : "d:/ymir work/ui/public/middle_button_01.sub",
					"over_image" : "d:/ymir work/ui/public/middle_button_02.sub",
					"down_image" : "d:/ymir work/ui/public/middle_button_03.sub",
				},
				{
					"name" : "cancel_button",
					"type" : "button",
					"x" : 170/2 + 5,
					"y" : 90,
					"text" : uiScriptLocale.CANCEL,
					"default_image" : "d:/ymir work/ui/public/middle_button_01.sub",
					"over_image" : "d:/ymir work/ui/public/middle_button_02.sub",
					"down_image" : "d:/ymir work/ui/public/middle_button_03.sub",
				},
			),
		},
	),
}

