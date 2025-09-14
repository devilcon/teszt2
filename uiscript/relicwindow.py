import uiScriptLocale
import item

EQUIPMENT_START_INDEX = 180
COSTUME_START_INDEX = item.COSTUME_SLOT_START

window = {
	"name" : "InventoryWindow",
	"x" : SCREEN_WIDTH / 2.5,
	"y" : SCREEN_HEIGHT / 3,
	"style" : ("movable", "float", "animate",),
	"width" : 240,
	"height" : 340,
	"children" :
	(
		{
			"name" : "board",
			"type" : "board",
			"style" : ("attach",),

			"x" : 0,
			"y" : 0,

			"width" : 240,
			"height" : 340,

			"children" :
			(
				{
					"name" : "TitleBar",
					"type" : "titlebar",
					"style" : ("attach",),

					"x" : 6,
					"y" : 7,

					"width" : 227,
					"color" : "yellow",

					"children" :
					(
						{
						"name":"TitleName",
						"type":"text",
						"x":120,
						"y":3,
						"text": "Ereklyebónusz",
						"text_horizontal_align":"center"
						},
					),
				},
				## Equipment Slot
				{
					"name" : "Equipment_Base",
					"type" : "expanded_image",

					"x" : 20,
					"y" : 35,

					"image" : "locale/hu/ui/relic_bg.png",

					"children" :
					(
						# {
							# "name" : "asdasd",
							# "type" : "image",

							# "x" : 140,
							# "y" : 86,

							# "image" : "icon/item/49996.png",
						# },
						{
							"name" : "SlotsBase",
							"type" : "slot",
							
							"x" : 0,
							"y" : 0,
							
							"width" : 240,
							"height" : 240,
							
							"slot" : (
									{ "index" : item.EQUIPMENT_RELIC_1, "x": 85, "y": 30, "width": 32, "height": 32 },
									{ "index" : item.EQUIPMENT_RELIC_2, "x": 33, "y": 86, "width": 32, "height": 32 },
									{ "index" : item.EQUIPMENT_RELIC_3, "x": 85, "y": 140, "width": 32, "height": 32 },
									{ "index" : item.EQUIPMENT_RELIC_4, "x": 140, "y": 86, "width": 32, "height": 32 },
							),
						},
					),
				},
				#info base
				{
					"name" : "Info_Base",
					"type" : "expanded_image",

					"x" : 20,
					"y" : 240,

					"image" : "d:/ymir work/ui/relic/relic_info_bg_2.png",

					"children" :
					(
						{
							"name": "text1",
							"type": "text",
							"x": 70,
							"y": 3,
							"text": "Ereklye státusz",
						},
						{
							"name": "GaugeBoard",
							"type": "window",

							"x": 0,
							"y": 20,

							"width": 200,
							"height": 35,

							"children":
							(
								{
									"name": "bg_image",
									"type": "expanded_image",
									"x": 0,
									"y": 0,
									"image" : "d:/ymir work/ui/relic/relic_info_bg_2.png",
								},
								{
									"name": "Gauge1",
									"type": "expanded_image",
									"x": 20,
									"y": 6,
									"image": "d:/ymir work/ui/relic/relic_gauge_1.png",
								},
								{
									"name": "Gauge2",
									"type": "expanded_image",
									"x": 65,
									"y": 6,
									"image": "d:/ymir work/ui/relic/relic_gauge_2.png",
								},
								{
									"name": "Gauge3",
									"type": "expanded_image",
									"x": 115,
									"y": 6,
									"image": "d:/ymir work/ui/relic/relic_gauge_3.png",
								},
								{
									"name": "Gauge4",
									"type": "expanded_image",
									"x": 160,
									"y": 6,
									"image": "d:/ymir work/ui/relic/relic_gauge_4.png",
								},
							),
						},
					),
				},
				{
					"name" : "Helptooltip",
					"type" : "button",

					"x" : 185,
					"y" : 9,

					"default_image" : "d:/ymir work/ui/pattern/q_mark_01.tga",
					"over_image" : "d:/ymir work/ui/pattern/q_mark_02.tga",
					"down_image" : "d:/ymir work/ui/pattern/q_mark_02.tga",
				},
				{
					"name" : "activate",
					"type" : "toggle_button",

					"x" : 19,
					"y" : 305,

					"text" : uiScriptLocale.DRAGONSOUL_ACTIVATE,

					"default_image" : "d:/ymir work/ui/dragonsoul/m_button01.tga",
					"over_image" : "d:/ymir work/ui/dragonsoul/m_button02.tga",
					"down_image" : "d:/ymir work/ui/dragonsoul/m_button03.tga",
				},

			),
		},
	),
}