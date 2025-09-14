import uiScriptLocale

window = {
	"name" : "SearchShop",

	"x" : (SCREEN_WIDTH - 820) / 2,
	"y" : SCREEN_HEIGHT / 6,
	
	"style" : ("movable", "animate", "float",),
	
	"width" : 880,
	"height" : 500,
	
	"children" :
	(
		{
			"name" : "Board",
			"type" : "board",
			
			"style" : ("attach",),
			
			"x" : 0,
			"y" : 0,
			
			"width" : 880,
			"height" : 500,
			
			"children" :
			(
				## TitleBar
				{
					"name" : "TitleBar",
					"type" : "titlebar",
					
					"style" : ("attach",),
					
					"x" : 8,
					"y" : 7,
					
					"width" : 865,
					
					"color" : "red",
					
					"children" :
					(
						{ "name" : "TitleName", "type" : "text", "x" : 0, "y" : -1, "text" : uiScriptLocale.SEARCH_SHOP_TITLE, "all_align" : "center" },
					),
				},
				{
					"name" : "ScrollBar",
					"type" : "scrollbar",

					"x" : 855,
					"y" : 32,
					"size" : 460,
				},
				## SearchBox
				{
					"name" : "SearchBox",
					"type" : "box",

					"x" : 140,
					"y" : 35,
					
					"width" : 710,
					"height" : 50,

					"color" : 0xFF6C6359,
					
					"children" :
					(
						## NameBox
						{
							"name" : "NameBox",
							"type" : "box",

							"x" : 15,
							"y" : 15,
							
							"width" : 410,
							"height" : 20,

							"color" : 0xFF6C6359,
							
							"children" : 
							(
								## NameBar
								{
									"name" : "NameBar",
									"type" : "bar",

									"x" : 1,
									"y" : 1,
									
									"width" : 410,
									"height" : 19,
								},
								## InputName
								{
									"name" : "InputName",
									"type" : "editline",
									
									"x" : 3,
									"y" : 3,
									
									"width" : 270,
									"height" : 18,
									
									"text_horizontal_align" : "left",
									
									"input_limit" : 24,
								},
								## SearchButton
								{
									"name" : "SearchButton",
									"type" : "button",
									
									"x" : 19,
									"y" : 1,
									
									"horizontal_align" : "right",
									
									"default_image" : "ui/search_button.tga",
									"over_image" : "ui/search_button_hover.tga",
									"down_image" : "ui/search_button.tga",
								},
							),
						},
						## PriceBox
						{
							"name" : "PriceBox",
							"type" : "box",

							"x" : 440,
							"y" : 15,
							
							"width" : 140,
							"height" : 20,

							"color" : 0xFF6C6359,
							
							"children" : 
							(
								## PriceBar
								{
									"name" : "PriceBar",
									"type" : "bar",

									"x" : 1,
									"y" : 1,
									
									"width" : 139,
									"height" : 19,
								},
								## InputPrice
								{
									"name" : "InputPrice",
									"type" : "editline",
									
									"x" : 3,
									"y" : 3,
									
									"width" : 139,
									"height" : 18,
									
									"text_horizontal_align" : "left",
									
									"only_number" : 1,
									"input_limit" : 15,
								},
							),
						},
						# SortButton
						# {
							# "name" : "SortButton",
							# "type" : "toggle_button",

							# "x" : 600,
							# "y" : 15,

							# "default_image" : "ui/ascending.tga",
							# "over_image" : "ui/ascending.tga",
							# "down_image" : "ui/descending.tga",
						# },
						## SaveButton
						{
							"name" : "SaveButton",
							"type" : "button",

							"x" : 630,
							"y" : 15,

							"default_image" : "ui/star.tga",
							"over_image" : "ui/star.tga",
							"down_image" : "ui/star.tga",
						},
						## ListButton
						{
							"name" : "ListButton",
							"type" : "button",

							"x" : 660,
							"y" : 15,

							"default_image" : "ui/list.tga",
							"over_image" : "ui/list.tga",
							"down_image" : "ui/list.tga",
						},
					),
				},
				## ItemsBox
				{
					"name" : "ItemsBox",
					"type" : "box",

					"x" : 140,
					"y" : 93,
					
					"width" : 710,
					"height" : 375,

					"color" : 0xFF6C6359,
					
					"children" :
					(
						{
							"name" : "ItemBarList",
							"type" : "listboxex",
							
							"x" : 6,
							"y" : 6,
							
							"width" : 200,
							"height" : 375,
							
							"itemstep" : 30,
							"viewcount" : 12,
						},
						# {
							# "name" : "ScrollBar",
							# "type" : "scrollbar",

							# "x" : 715,
							# "y" : -60,
							# "size" : 460,
						# },
					),
				},
				## FilterBox
				# {
					# "name" : "FilterBox",
					# "type" : "box",

					# "x" : 13,
					# "y" : 35,
					
					# "width" : 105,
					# "height" : 450,

					# "color" : 0xFF6C6359,
					
					# "children" :
					# (
						# {
							# "name" : "ItemBarList",
							# "type" : "listboxex",
							
							# "x" : 6,
							# "y" : 6,
							
							# "width" : 110,
							# "height" : 450,
							
							# "itemstep" : 30,
							# "viewcount" : 10,
						# },
						# {
							# "name" : "ScrollBar",
							# "type" : "scrollbar",

							# "x" : 110,
							# "y" : 0,
							# "size" : 450,
						# },
					# ),
				# },
				{
					"name" : "FirstButton",
					"type" : "button",
					
					"x" : 405,
					"y" : 475,
					
					"default_image" : "d:/ymir work/ui/privatesearch/private_first_prev_btn_01.sub",
					"over_image" : "d:/ymir work/ui/privatesearch/private_first_prev_btn_02.sub",
					"down_image" : "d:/ymir work/ui/privatesearch/private_first_prev_btn_02.sub",
				},
				{
					"name" : "PrevButton",
					"type" : "button",
					
					"x" : 420,
					"y" : 475,
					
					"default_image" : "d:/ymir work/ui/privatesearch/private_prev_btn_01.sub",
					"over_image" : "d:/ymir work/ui/privatesearch/private_prev_btn_02.sub",
					"down_image" : "d:/ymir work/ui/privatesearch/private_prev_btn_02.sub",
				},
				{
					"name" : "NextButton",
					"type" : "button",
					
					"x" : 460,
					"y" : 475,
					
					"default_image" : "d:/ymir work/ui/privatesearch/private_next_btn_01.sub",
					"over_image" : "d:/ymir work/ui/privatesearch/private_next_btn_02.sub",
					"down_image" : "d:/ymir work/ui/privatesearch/private_next_btn_02.sub",
				},
				{
					"name" : "LastButton",
					"type" : "button",
					
					"x" : 473,
					"y" : 475,
					
					"default_image" : "d:/ymir work/ui/privatesearch/private_last_next_btn_01.sub",
					"over_image" : "d:/ymir work/ui/privatesearch/private_last_next_btn_02.sub",
					"down_image" : "d:/ymir work/ui/privatesearch/private_last_next_btn_02.sub",
				},
				{
					"name" : "PageText",
					"type" : "text",

					"x" : 440,
					"y" : 473,

					"text" : "1",
				},
			),
		},
	),
}
