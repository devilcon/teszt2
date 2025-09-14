import uiScriptLocale

window = {
	"name" : "InventoryWindowButtons",

	"x" : 0,
	"y" : 0,

	"width" : 100,
	"height" : 100+22,

	"style" : ("float", "not_pick",),

	"children" :
	(
		{
			"name" : "EQTAB1",
			"type" : "radio_button",
			"x" : 26,
			"y" : 23,
			"default_image" : "d:/ymir work/ui/inventory/eqtabclosed_1.tga",
			"over_image" : "d:/ymir work/ui/inventory/eqtabclosed_1.tga",
			"down_image" : "d:/ymir work/ui/inventory/eqtabopen_1.tga",
			"tooltip_text" : uiScriptLocale.INVENTORY_WINDOW_DEFAULT,
			"children" :
			(
				{
					"name" : "Equipment_Tab_01_Print",
					"type" : "text",
					"x" : 1,
					"y" : -1,
					"all_align" : "center",
					"text" : "I",
				},
			),
		},
		{
			"name" : "EQTAB2",
			"type" : "radio_button",
			"x" : 26,
			"y" : 45,
			"default_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"over_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"down_image" : "d:/ymir work/ui/inventory/eqtabopen_2.tga",
			"tooltip_text" : uiScriptLocale.INVENTORY_WINDOW_COSTUME,
			"children" :
			(
				{
					"name" : "Equipment_Tab_02_Print",
					"type" : "text",
					"x" : 1,
					"y" : -1,
					"all_align" : "center",
					"text" : "II",
				},
			),
		},
		{
			"name" : "EQTAB3",
			"type" : "radio_button",
			"x" : 26,
			"y" : 67,
			"default_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"over_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"down_image" : "d:/ymir work/ui/inventory/eqtabopen_2.tga",
			"tooltip_text" : uiScriptLocale.INVENTORY_WINDOW_TALISMAN,
			"children" :
			(
				{
					"name" : "Equipment_Tab_02_Print",
					"type" : "text",
					"x" : 1,
					"y" : -1,
					"all_align" : "center",
					"text" : "III",
				},
			),
		},
		{
			"name" : "EQTAB4",
			"type" : "radio_button",
			"x" : 26,
			"y" : 67+22,
			"default_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"over_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"down_image" : "d:/ymir work/ui/inventory/eqtabopen_2.tga",
			"tooltip_text" : uiScriptLocale.INVENTORY_WINDOW_BUFFI,
			"children" :
			(
				{
					"name" : "Equipment_Tab_02_Print",
					"type" : "text",
					"x" : 1,
					"y" : -1,
					"all_align" : "center",
					"text" : "IV",
				},
			),
		},
		{
			"name" : "EQTAB5",
			"type" : "radio_button",
			"x" : 26,
			"y" : 67+22+22,
			"default_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"over_image" : "d:/ymir work/ui/inventory/eqtabclosed_2.tga",
			"down_image" : "d:/ymir work/ui/inventory/eqtabopen_2.tga",
			"tooltip_text" : uiScriptLocale.INVENTORY_WINDOW_WEDDING,
			"children" :
			(
				{
					"name" : "Equipment_Tab_02_Print",
					"type" : "text",
					"x" : 1,
					"y" : -1,
					"all_align" : "center",
					"text" : "V",
				},
			),
		},
	),
}
