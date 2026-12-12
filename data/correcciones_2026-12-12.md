# Correcciones aplicadas a data/catalogo.json — 2026-12-12

Origen: revision_json de /workspace/knowledge/sumi/fichas_productos.json. Aprobadas por Diego el 2026-12-12 («Sí, aplícalas todas»).
Los slugs (URLs) no cambian, para no romper enlaces ni las referencias de Sumi.

## cartuchos-para-tatuar-kwadron (parcial)
- Sumi: Nombre oficial: «KWADRON Cartridge System».
- Sumi: modelos «RL, RS, M1, RM» son genéricos del catálogo; la marca usa sus propios nombres de línea y códigos.
- nombre: "Cartuchos para tatuar" → "KWADRON Cartridge System"
- descripcion: "Cartuchos para tatuar de Kwadron para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos del KWADRON Cartridge System para máquinas de cartucho. Dinos configuración y calibre y te cotizamos."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["configuración (por ejemplo TRL, ERL, RSMT o RLLT)", "calibre"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## cartuchos-craft-cheyenne (verificada)
- Sumi: Cheyenne no usa «RM»: su magnum curvo es «Magnum Softedge». «M1» es «Magnum».
- Sumi: modelos «RL, RS, M1, RM» son genéricos del catálogo; la marca usa sus propios nombres de línea y códigos.
- nombre: "Cartuchos Craft" → "Cheyenne Craft Cartridges"
- descripcion: "Cartuchos Craft de Cheyenne para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos Craft de Cheyenne en líneas Liner, Shader, Magnum y Magnum Softedge. Elige configuración y caja de 10 o 20."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["línea", "configuración", "caja de 10 o de 20"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## cartuchos-safety-cheyenne (verificada)
- Sumi: Magnum curvo = «Magnum Softedge»; no existe «RM» con ese nombre.
- Sumi: modelos «RL, RS, M1, RM» son genéricos del catálogo; la marca usa sus propios nombres de línea y códigos.
- Sumi: Cheyenne también vende «Liner Capillary Cartridges» (aparecen en su tienda); no están en el catálogo.
- nombre: "Cartuchos Safety" → "Cheyenne Safety Cartridges"
- descripcion: "Cartuchos Safety de Cheyenne para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos Safety de Cheyenne con 167 configuraciones entre liners, shaders y magnums. Se venden en caja de 10 o 20."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["línea", "configuración", "caja de 10 o de 20"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## cartuchos-para-tatuar-bishop-da-vinci (sin_verificar)
- Sumi: No se pudo abrir la ficha oficial: bishoprotary.com devuelve página vacía al lector. Todo queda [DUDA].
- descripcion: "Cartuchos para tatuar de Bishop Da Vinci para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos para tatuar Bishop Da Vinci. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["configuración", "calibre"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## cartuchos-para-tatuar-emalla (parcial)
- Sumi: Falta indicar la serie (Eliot, Eliot Pro, Evol, Fineline) en «variantes».
- Sumi: modelos «RL, RS, M1, RM» son genéricos del catálogo; la marca usa sus propios nombres de línea y códigos.
- nombre: "Cartuchos para tatuar" → "EMALLA Tattoo Cartridge Needles"
- descripcion: "Cartuchos para tatuar de Emalla para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos Emalla en series Eliot, Eliot Pro, Evol y Eliot Fineline. Dinos serie, configuración y calibre."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["serie", "configuración", "calibre"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## cartuchos-para-tatuar-empire (sin_verificar)
- descripcion: "Cartuchos para tatuar de Empire para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos para tatuar Empire. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["configuración", "calibre"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## cartuchos-para-tatuar-dragonhawk-mast (parcial)
- Sumi: Falta indicar la línea Mast en variantes.
- nombre: "Cartuchos para tatuar" → "Mast Tattoo Cartridge Needles"
- marca: "Dragonhawk/Mast" → "Mast (Dragonhawk)"
- descripcion: "Cartuchos para tatuar de Dragonhawk/Mast para tatuar. Los cartuchos se cotizan en las configuraciones RL, RS, M1 y RM." → "Cartuchos Mast de Dragonhawk en caja de 20, en varias líneas. Dinos línea, configuración y calibre."
- variantes: ["configuración (RL, RS, M1 o RM)", "calibre o tamaño que usas"] → ["línea", "configuración", "calibre"]
- modelos: ["RL (liner)", "RS (shader)", "M1 (magnum)", "RM (magnum curvo)"] → null

## agujas-de-barra-kingpin (parcial)
- Sumi: Agregar variante «acabado (pulido o texturizado)».
- nombre: "Agujas de barra" → "Kingpin Pre-Made Needles"
- descripcion: "Agujas de barra de Kingpin: agujas soldadas en barra para máquinas de bobina o rotativas." → "Agujas en barra Kingpin, en acabado pulido o texturizado, para setup con tubo y grip."
- variantes: ["configuración", "calibre o tamaño"] → ["acabado", "configuración", "calibre"]

## agujas-de-barra-dragonhawk (parcial)
- nombre: "Agujas de barra" → "Dragonhawk Tattoo Needles"
- descripcion: "Agujas de barra de Dragonhawk: agujas soldadas en barra para máquinas de bobina o rotativas." → "Agujas en barra Dragonhawk en caja de 50, en configuraciones liner, shader y magnum."
- variantes: ["configuración", "calibre o tamaño"] → ["configuración", "calibre"]

## guantes-de-nitrilo-ambiderm (parcial)
- Sumi: «Caja de 100 piezas» en la descripción no se confirmó en la página oficial.
- nombre: "Guantes de nitrilo" → "Guante Nitrilo Ambiderm"
- descripcion: "Guantes de nitrilo desechables de Ambiderm para trabajar en la estación con cada cliente. Presentación de referencia: caja de 100 piezas." → "Guantes de nitrilo Ambiderm, libres de polvo, con yemas texturizadas y ambidiestros."

## guantes-de-nitrilo-adenna (sin_verificar)
- Sumi: La web oficial (theadenna.com) no cargó. [DUDA: todo.]
- descripcion: "Guantes de nitrilo desechables de Adenna para trabajar en la estación con cada cliente. Presentación de referencia: caja de 100 piezas." → "Guantes de nitrilo Adenna. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## guantes-de-nitrilo-gorilla (parcial)
- Sumi: Marca oficial: «Gorilla Glove».
- Sumi: Color: en la web solo se vio negro; la variante «color» del catálogo no aplica salvo otra línea.
- Sumi: La tienda oficial vende por case de 10 cajas [DUDA: venta por caja suelta].
- nombre: "Guantes de nitrilo" → "Gorilla Black Nitrile Exam Gloves – Heavyweight"
- marca: "Gorilla" → "Gorilla Glove"
- descripcion: "Guantes de nitrilo desechables de Gorilla para trabajar en la estación con cada cliente. Presentación de referencia: caja de 100 piezas." → "Guantes de nitrilo negros Gorilla, versión heavyweight, en tallas XS a XL."
- variantes: ["talla", "color"] → ["talla"]

## ink-caps-saferly (sin_verificar)
- Sumi: No se encontró sitio oficial de Saferly; solo distribuidores (5-ave.com, darklab.com, starrtattoo.com). [DUDA: tamaños.]
- descripcion: "Vasitos desechables para tinta, para separar cada color o mezcla durante la sesión." → "Ink caps Saferly. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## barrier-film-saferly (sin_verificar)
- Sumi: No se encontró sitio oficial de Saferly; solo distribuidores (darklab.com, blacktigertattoosupply.com). [DUDA: medidas del rollo.]
- descripcion: "Rollos de film adhesivo de barrera para cubrir las superficies de la estación." → "Barrier film Saferly. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## cubre-maquina-y-cubre-clip-cord-tatsoul (verificada)
- Sumi: Las bolsas para pen son de la marca «Jet Black Supply» vendidas por TATSoul, no TATSoul propiamente.
- Sumi: Las piezas son productos distintos: separar «cubre clip cord» y «bolsa para máquina».
- nombre: "Cubre máquina y cubre clip cord" → "Clip Cord Sleeves y bolsas para pen con cable"
- descripcion: "Fundas desechables de TATSoul para la máquina y el clip cord." → "Fundas desechables para clip cord (125 piezas) y bolsas para pen con cable (200 piezas), vendidas por TATSoul."
- variantes: ["pieza (cubre máquina o cubre clip cord)", "presentación"] → ["pieza"]

## cubre-maquina-y-cubre-clip-cord-saferly (sin_verificar)
- Sumi: No se encontró sitio oficial de Saferly ni ficha de fundas. [DUDA: todo.]
- descripcion: "Fundas desechables de Saferly para la máquina y el clip cord." → "Cubre máquina y cubre clip cord Saferly. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## grips-desechables-cheyenne (verificada)
- Sumi: CORREGIR: la descripción «para usar con cartuchos» es incompleta; la marca dice que solo entran en HAWK Pen, HAWK Pen Unio, SOL Nova y SOL Nova Unlimited.
- Sumi: Variante correcta: «tamaño (Ergo One Inch, Ergo Round, Ergo Long)».
- nombre: "Grips desechables" → "Cheyenne Disposable Grips"
- descripcion: "Grips desechables de Cheyenne para usar con cartuchos." → "Grips desechables Cheyenne en paquete de 6, en tres tamaños, para máquinas HAWK Pen y SOL Nova."
- variantes: ["tamaño o diámetro"] → ["tamaño"]

## grips-desechables-kwadron (sin_verificar)
- descripcion: "Grips desechables de Kwadron para usar con cartuchos." → "Grips desechables Kwadron. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## papel-transfer-termico-spirit (parcial)
- Sumi: Marca: «reproFX Spirit».
- Sumi: «hojas o rollo»: [DUDA] solo se confirmaron cajas de hojas; rollo no aparece.
- Sumi: Existen también papeles Freehand (para dibujar a mano) y Sheet Carbon (caja de 200).
- nombre: "Papel transfer térmico" → "reproFX Spirit Thermal Tattoo Transfer Paper"
- marca: "Spirit" → "reproFX Spirit"
- descripcion: "Papel transfer térmico de Spirit, en hojas o rollo, para pasar el stencil a la piel." → "Papel térmico reproFX Spirit para stencil, en versiones Classic, Vegan y Green."
- variantes: ["hojas o rollo", "tamaño"] → ["versión", "cantidad de cajas"]

## papel-transfer-termico-dragonhawk (parcial)
- Sumi: «hojas o rollo»: solo hojas confirmadas.
- nombre: "Papel transfer térmico" → "Dragonhawk Transfer Stencil Paper"
- descripcion: "Papel transfer térmico de Dragonhawk, en hojas o rollo, para pasar el stencil a la piel." → "Papel transfer Dragonhawk para stencil, en paquetes de 15, 25, 50 o 100 hojas."
- variantes: ["hojas o rollo", "tamaño"] → ["paquete"]

## gel-de-stencil-stencil-stuff (parcial)
- Sumi: Es «solución» líquida, no gel.
- nombre: "Gel de stencil" → "Stencil Stuff Tattoo Stencil Application Solution"
- descripcion: "Gel de stencil de Stencil Stuff para transferir y fijar el stencil." → "Solución Stencil Stuff para aplicar el stencil."

## gel-de-stencil-electrum (verificada)
- Sumi: Nombre oficial: «Stencil Primer» (no gel).
- nombre: "Gel de stencil" → "Electrum Premium Tattoo Stencil Primer"
- descripcion: "Gel de stencil de Electrum para transferir y fijar el stencil." → "Stencil Primer de Electrum para transferir el stencil, en 2 y 4 oz."

## gel-de-stencil-spirit (verificada)
- Sumi: CORREGIR nombre: es «Spirit Transfer Cream» (crema), no «gel de stencil».
- Sumi: Agregar variante «versión (Classic, Green, Vegan)».
- nombre: "Gel de stencil" → "Spirit Transfer Cream"
- marca: "Spirit" → "reproFX Spirit"
- descripcion: "Gel de stencil de Spirit para transferir y fijar el stencil." → "Crema de transferencia Spirit para stencil, en versión Classic, Green o Vegan, de 1 a 8 oz."
- variantes: ["presentación"] → ["versión", "tamaño (1, 2, 4 u 8 oz)"]

## green-soap-clean-cosmetics (sin_verificar)
- descripcion: "Green soap de Clean Cosmetics, el jabón verde que se usa en la estación de tatuaje." → "Green soap Clean Cosmetics. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## green-soap-tattoo-goo (parcial)
- Sumi: CORREGIR: Tattoo Goo no vende «green soap». Su producto es «Antimicrobial Soap», jabón de aftercare para el cliente, no jabón verde de estación.
- Sumi: Mover a aftercare o cambiar por otra marca de green soap.
- nombre: "Green soap" → "Jabón de aftercare Tattoo Goo"
- descripcion: "Green soap de Tattoo Goo, el jabón verde que se usa en la estación de tatuaje." → "Jabón líquido Tattoo Goo para el cuidado del tatuaje, en botella con bomba de 3 oz."
- variantes: ["presentación"] → ["cantidad"]

## desinfectante-de-superficies-metrex-cavicide (sin_verificar)
- Sumi: La web oficial metrex.com no cargó (error/timeout). [DUDA: presentaciones.]
- descripcion: "Desinfectante de superficies CaviCide, de Metrex, para la estación de trabajo." → "Desinfectante de superficies Metrex CaviCide. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## toallitas-desinfectantes-metrex-caviwipes (sin_verificar)
- Sumi: La web oficial metrex.com no cargó. Hay folletos en sitios de terceros (vitalitymedical.com) sin revisar. [DUDA: presentaciones.]
- descripcion: "Toallitas CaviWipes, de Metrex, para limpiar y desinfectar superficies de la estación." → "Toallitas desinfectantes Metrex CaviWipes. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## desinfectante-de-superficies-madacide (parcial)
- Sumi: Nombre oficial «MadaCide-FD»; fabricante Mada Medical.
- nombre: "Desinfectante de superficies" → "MadaCide-FD"
- marca: "Madacide" → "Mada Medical"
- descripcion: "Desinfectante de superficies Madacide para la estación de trabajo." → "MadaCide-FD de Mada Medical, limpiador listo para usar en superficies duras de la estación."

## alcohol (generica)
- descripcion: "Alcohol de uso general en la estación de tatuaje." → "Alcohol de uso general para la estación de tatuaje."

## contenedor-de-punzocortantes-rpbi (generica)
- Sumi: Sin cambios. No citar norma sin verificarla.
- descripcion: "Contenedor rígido rojo para desechar punzocortantes (RPBI)." → "Contenedor rígido rojo para desechar cartuchos y agujas usados."

## pelicula-segunda-piel-saniderm (parcial)
- Sumi: «rollo u hojas»: [DUDA: hojas no confirmadas].
- nombre: "Película segunda piel" → "Saniderm Artist Roll"
- descripcion: "Película de segunda piel de Saniderm: vendaje adhesivo transpirable, en rollo u hojas, para cubrir el tatuaje." → "Película Saniderm en rollo de 10.2 pulgadas de ancho para cortar a la medida."
- variantes: ["rollo u hojas", "ancho o tamaño"] → ["cantidad de rollos"]

## pelicula-segunda-piel-dermalize (parcial)
- Sumi: Agregar la línea (Pro, Phantom, Total Black) como variante.
- nombre: "Película segunda piel" → "Dermalize Pro, Phantom y Total Black"
- descripcion: "Película de segunda piel de Dermalize: vendaje adhesivo transpirable, en rollo u hojas, para cubrir el tatuaje." → "Película Dermalize en rollo y hojas precortadas de 15 x 10 cm."
- variantes: ["rollo u hojas", "ancho o tamaño"] → ["línea", "rollo u hojas precortadas"]

## pelicula-segunda-piel-second-skin (sin_verificar)
- Sumi: La web secondskin.ink no cargó. [DUDA: confirmar que «Second Skin» es esa marca y sus medidas.]
- descripcion: "Película de segunda piel de Second Skin: vendaje adhesivo transpirable, en rollo u hojas, para cubrir el tatuaje." → "Película segunda piel Second Skin. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## butter-para-tatuaje-hustle-butter (parcial)
- Sumi: Nombre oficial: «Hustle Butter Deluxe Tattoo Balm».
- nombre: "Butter para tatuaje" → "Hustle Butter Deluxe Tattoo Balm"
- descripcion: "Butter de Hustle Butter, un bálsamo para usar durante y después de la sesión de tatuaje." → "Hustle Butter Deluxe, bálsamo para usar durante y después de la sesión, en 5 fl oz."
- variantes: ["presentación"] → ["cantidad"]

## butter-para-tatuaje-mad-rabbit (parcial)
- Sumi: CORREGIR: Mad Rabbit no vende «butter»; su producto es «Tattoo Balm», orientado al cliente, no a la sesión.
- nombre: "Butter para tatuaje" → "Mad Rabbit Tattoo Balm"
- descripcion: "Butter de Mad Rabbit, un bálsamo para usar durante y después de la sesión de tatuaje." → "Bálsamo para tatuaje Mad Rabbit, en varios aromas."
- variantes: ["presentación"] → ["aroma", "cantidad"]

## butter-para-tatuaje-tattoo-goo (parcial)
- Sumi: Nombre oficial: «Pro Process Butter».
- nombre: "Butter para tatuaje" → "Tattoo Goo Pro Process Butter"
- descripcion: "Butter de Tattoo Goo, un bálsamo para usar durante y después de la sesión de tatuaje." → "Tattoo Goo Pro Process Butter para usar durante la sesión; también en sobres individuales."

## piel-sintetica-reelskin (verificada)
- Sumi: Marca: «ReelSkin». Variante «tamaño» = Small/Medium/Large; agregar «tono».
- nombre: "Piel sintética" → "ReelSkin Synthetic Tattoo Practice Skin"
- marca: "Reelskin" → "ReelSkin"
- descripcion: "Láminas de piel sintética de Reelskin para practicar." → "Piel sintética ReelSkin para practicar, en tamaños chico, mediano y grande, varios tonos y formas 3D."
- variantes: ["tamaño", "cantidad de láminas"] → ["tamaño", "tono", "cantidad"]

## piel-sintetica-a-pound-of-flesh (verificada)
- Sumi: Variante «tamaño» debería ser «forma y tamaño» + «tono».
- nombre: "Piel sintética" → "A Pound of Flesh Tattooable Synthetic Skin"
- descripcion: "Láminas de piel sintética de A Pound of Flesh para practicar." → "Piel sintética A Pound of Flesh en lienzos planos y formas 3D, en varios tonos."
- variantes: ["tamaño", "cantidad de láminas"] → ["forma y tamaño", "tono"]

## tinta-negra-dynamic (parcial)
- Sumi: Agregar los nombres de los negros como variante «tono de negro».
- Sumi: «1 oz u 8 oz»: solo 8 oz confirmado en texto.
- nombre: "Tinta negra" → "Dynamic Black Tattoo Ink"
- marca: "Dynamic" → "Dynamic Color"
- descripcion: "Tintas negras de Dynamic para tatuar, para línea y relleno." → "Tintas negras Dynamic: BLK, Triple Black, Union Black, Ganga x Dynamic y BLKout, para línea, relleno y grises."
- variantes: ["presentación (1 oz u 8 oz)", "tono de negro"] → ["tono de negro", "presentación"]

## negro-de-linea-kuro-sumi (parcial)
- Sumi: Nombre oficial: «Outlining Ink».
- nombre: "Negro de línea" → "Kuro Sumi Outlining Ink"
- descripcion: "Negro de línea Kuro Sumi para tatuar contornos." → "Kuro Sumi Outlining Ink, negro para contornos."

## tinta-negra-panthera (parcial)
- Sumi: Agregar variante «No Cap 01–04».
- nombre: "Tinta negra" → "Panthera Black Ink No Cap"
- marca: "Panthera" → "Panthera Ink"
- descripcion: "Tinta negra Panthera para tatuar." → "Tintas negras Panthera de la serie No Cap (01 a 04), hechas en Italia."
- variantes: ["presentación"] → ["número (No Cap 01 a 04)", "presentación"]

## sets-de-greywash-dynamic (parcial)
- nombre: "Sets de greywash" → "Dynamic Greywash"
- marca: "Dynamic" → "Dynamic Color"
- descripcion: "Sets de grises (greywash) de Dynamic para trabajar en negro y gris." → "Greywash Dynamic en sets de 1 y 4 oz, sueltos #20 a #80 y grises opacos Smoke."

## sets-gray-wash-eternal-ink (parcial)
- nombre: "Sets Gray Wash" → "Eternal Ink Gray Wash Set"
- descripcion: "Sets de grises Gray Wash de Eternal Ink para trabajar en negro y gris." → "Set Gray Wash de Eternal Ink con grises premezclados claro, medio y oscuro."
- variantes: ["set o presentación"] → ["cantidad de sets"]

## colores-sueltos-eternal-ink (parcial)
- nombre: "Colores sueltos" → "Colores sueltos Eternal Ink"
- descripcion: "Tintas de color de Eternal Ink que se cotizan por color suelto." → "Colores sueltos de Eternal Ink; dinos qué colores buscas."
- variantes: ["qué colores buscas", "presentación"] → ["color", "presentación"]

## sets-de-color-eternal-ink (verificada)
- Sumi: Variante «set» = Sample 12 / Top 25 / Silver 50 / Gold 60 / Full 67 / Concentrates.
- nombre: "Sets de color" → "Eternal Ink Standard Sets"
- descripcion: "Sets de tintas de color de Eternal Ink." → "Sets de color Eternal Ink de 12, 25, 50, 60 y 67 colores, más set de concentrados."
- variantes: ["set", "presentación"] → ["set"]

## tinta-blanca-dynamic (parcial)
- Sumi: CORREGIR nombre: «Dynamic Non Mixing Heavy White».
- Sumi: «para luces y resaltes» no viene de la fuente oficial: quitar o confirmar.
- nombre: "Tinta blanca" → "Dynamic Non Mixing Heavy White"
- marca: "Dynamic" → "Dynamic Color"
- descripcion: "Tinta blanca Dynamic Heavy White para luces y resaltes." → "Dynamic Non Mixing Heavy White, tinta blanca de Dynamic."
- modelos: ["Heavy White"] → null

## tintas-de-color-fusion (parcial)
- nombre: "Tintas de color" → "Fusion Tattoo Ink"
- descripcion: "Tintas de color de Fusion para tatuar." → "Tintas de color Fusion en botella suelta y sets."
- variantes: ["qué colores buscas", "presentación"] → ["color", "presentación"]

## tintas-de-color-radiant (parcial)
- Sumi: Marca oficial: «Radiant Colors».
- Sumi: Distribuidor (Miami Tattoo Supplies) dice que se fabrica en México; [DUDA: no verificado en sitio oficial].
- nombre: "Tintas de color" → "Radiant Colors Tattoo Ink"
- marca: "Radiant" → "Radiant Colors"
- descripcion: "Tintas de color de Radiant para tatuar." → "Tintas de color Radiant Colors en 1/2, 1 y 2 oz, y sets de 10 a 101 colores."
- variantes: ["qué colores buscas", "presentación"] → ["color", "presentación (1/2, 1 o 2 oz)"]

## tintas-de-color-intenze (parcial)
- nombre: "Tintas de color" → "INTENZE Professional Tattoo Ink"
- descripcion: "Tintas de color de Intenze para tatuar." → "Tintas de color Intenze en botellas de 0.5 a 4 oz y sets."
- variantes: ["qué colores buscas", "presentación"] → ["color", "presentación"]

## tintas-de-color-solid-ink (parcial)
- nombre: "Tintas de color" → "Solid Ink"
- descripcion: "Tintas de color de Solid Ink para tatuar." → "Tintas de color Solid Ink, con más de 100 tonos."
- variantes: ["qué colores buscas", "presentación"] → ["color", "presentación"]

## mixing-solution-dynamic (parcial)
- Sumi: Nombre oficial: «Dynamic 00 Tattoo Ink Mixing Solution».
- nombre: "Mixing solution" → "Dynamic 00 Tattoo Ink Mixing Solution"
- marca: "Dynamic" → "Dynamic Color"
- descripcion: "Solución para diluir tintas y crear grises, de Dynamic." → "Dynamic 00 Mixing Solution para diluir tinta y crear grises."

## mixing-solution-eternal-ink (sin_verificar)
- Sumi: La ficha oficial no cargó (página de producto 404/sin contenido). [DUDA: nombre y tamaños.]
- descripcion: "Solución para diluir tintas y crear grises, de Eternal Ink." → "Mixing solution Eternal Ink. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## maquina-para-tatuar-cheyenne (verificada)
- Sumi: CORREGIR modelos: «SOL Nova Unlimited» (y II) y «HAWK Pen 2».
- Sumi: Ambas son inalámbricas; la variante «tipo» no aplica a esos modelos.
- nombre: "Máquina para tatuar" → "Cheyenne SOL Nova Unlimited y HAWK Pen 2"
- descripcion: "Máquinas para tatuar de Cheyenne. Dinos si buscas tipo pen, rotativa o inalámbrica con batería y te cotizamos." → "Máquinas inalámbricas Cheyenne: SOL Nova Unlimited (4 carreras) y HAWK Pen 2 (3.5 mm)."
- variantes: ["modelo", "tipo (pen, rotativa o inalámbrica con batería)"] → ["modelo"]
- modelos: ["Sol Nova", "Hawk Pen"] → ["SOL Nova Unlimited", "SOL Nova Unlimited II", "HAWK Pen 2"]

## maquina-para-tatuar-fk-irons (parcial)
- Sumi: CORREGIR modelo: «Spektra Flux» ya no aparece en la comparativa oficial; el modelo actual es «Flux Max». [DUDA: si se sigue vendiendo.]
- nombre: "Máquina para tatuar" → "FK Irons Flux Max"
- descripcion: "Máquinas para tatuar de FK Irons. Dinos si buscas tipo pen, rotativa o inalámbrica con batería y te cotizamos." → "Máquinas FK Irons: Flux Max, ONE Adjust, ONE Update y Xion. Dinos cuál buscas."
- variantes: ["modelo", "tipo (pen, rotativa o inalámbrica con batería)"] → ["modelo"]
- modelos: ["Spektra Flux"] → ["Flux Max", "ONE Adjust", "ONE Update", "Xion"]

## maquina-para-tatuar-bishop (sin_verificar)
- descripcion: "Máquinas para tatuar de Bishop. Dinos si buscas tipo pen, rotativa o inalámbrica con batería y te cotizamos." → "Máquina para tatuar Bishop. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## maquina-para-tatuar-ez (parcial)
- Sumi: CORREGIR modelo «Evo» → «EvoTech»; P2S = «Portex Generation 2S».
- Sumi: Ambos son inalámbricos.
- nombre: "Máquina para tatuar" → "EZ EvoTech y Portex Generation 2S (P2S)"
- marca: "EZ" → "EZ Tattoo"
- descripcion: "Máquinas para tatuar de EZ. Dinos si buscas tipo pen, rotativa o inalámbrica con batería y te cotizamos." → "Pens inalámbricas EZ: EvoTech y P2S, con carrera de 3.5 mm."
- variantes: ["modelo", "tipo (pen, rotativa o inalámbrica con batería)"] → ["modelo"]
- modelos: ["P2S", "Evo"] → ["EvoTech", "Portex Generation 2S (P2S)"]

## maquina-para-tatuar-bronc (verificada)
- Sumi: Agregar modelo «V2» (el catálogo no trae modelos). Bronc tiene más modelos (por ejemplo X Wireless Short Pen) sin revisar.
- nombre: "Máquina para tatuar" → "BRONC V2 Wireless Tattoo Pen"
- descripcion: "Máquinas para tatuar de Bronc. Dinos si buscas tipo pen, rotativa o inalámbrica con batería y te cotizamos." → "BRONC V2, pen inalámbrica de 3.5 mm con dos baterías."
- variantes: ["modelo", "tipo (pen, rotativa o inalámbrica con batería)"] → ["cantidad"]
- modelos: null → ["V2"]

## maquina-para-tatuar-dragonhawk-mast (parcial)
- Sumi: Precisar «Fold» → «Fold 2 Pro» (o Fold 3 Ultra).
- nombre: "Máquina para tatuar" → "Mast Tour y Mast Fold 2 Pro"
- marca: "Dragonhawk/Mast" → "Mast (Dragonhawk)"
- descripcion: "Máquinas para tatuar de Dragonhawk/Mast. Dinos si buscas tipo pen, rotativa o inalámbrica con batería y te cotizamos." → "Pens inalámbricas Mast de Dragonhawk: Mast Tour (3.5 mm) y Mast Fold 2 Pro (carrera ajustable)."
- variantes: ["modelo", "tipo (pen, rotativa o inalámbrica con batería)"] → ["modelo"]
- modelos: ["Mast Tour", "Fold"] → ["Mast Tour", "Mast Fold 2 Pro"]

## mesa-o-camilla-tatsoul (parcial)
- nombre: "Mesa o camilla" → "TATSoul Tattoo Client Chairs"
- descripcion: "Mesas y camillas de TATSoul para el estudio. Se cotizan bajo pedido." → "Sillones y camas TATSoul para el estudio. Se cotizan bajo pedido."

## mesa-o-camilla-comfort-soul (parcial)
- Sumi: Marca oficial: «ComfortSoul».
- Sumi: Agregar modelo (Solara Elite u otro).
- nombre: "Mesa o camilla" → "ComfortSoul Solara Elite"
- marca: "Comfort Soul" → "ComfortSoul"
- descripcion: "Mesas y camillas de Comfort Soul para el estudio. Se cotizan bajo pedido." → "Camilla eléctrica ComfortSoul Solara Elite con control remoto. Bajo pedido."
- variantes: ["modelo", "medidas o características que buscas"] → ["cantidad"]
- modelos: null → ["Solara Elite"]

## fuente-de-poder-critical (parcial)
- Sumi: «Fuente de poder digital para máquinas con cable»: la línea actual de Critical es mayormente de baterías inalámbricas (Connect). Separar fuente de mesa y batería.
- nombre: "Fuente de poder" → "Baterías y bases Critical Connect"
- marca: "Critical" → "Critical Tattoo"
- descripcion: "Fuente de poder digital de Critical para máquinas con cable." → "Fuentes y baterías Critical para máquinas de tatuar. Dinos qué máquina usas y te cotizamos."
- variantes: ["modelo de máquina con la que la usarás"] → ["pieza", "máquina con la que la usarás"]

## fuente-de-poder-cheyenne (sin_verificar)
- Sumi: Existe «Power Unit III» y «PU 4» (URLs oficiales), pero las páginas de cheyennetattoo.com redirigen a la home y no cargaron la ficha. [DUDA: modelo y specs.]
- descripcion: "Fuente de poder digital de Cheyenne para máquinas con cable." → "Fuente de poder Cheyenne. Aún no confirmamos la ficha oficial de este producto: pregunta por detalles."

## pedal-ez (verificada)
- Sumi: Agregar modelo según tipo (inalámbrico MT o con cable Pro-design/Delta).
- nombre: "Pedal" → "Pedales EZ"
- marca: "EZ" → "EZ Tattoo"
- descripcion: "Pedal de EZ para máquinas de tatuar, con cable o inalámbrico." → "Pedales EZ con cable o inalámbricos. Dinos tu máquina para confirmar compatibilidad."
- variantes: ["con cable o inalámbrico"] → ["modelo"]

## pedal-tatsoul (parcial)
- Sumi: «con cable o inalámbrico»: [DUDA] el pedal propio de TATSoul no se confirmó inalámbrico; los inalámbricos de esa página son Critical.
- nombre: "Pedal" → "TATSoul Gen 2 Premium Foot Switch"
- descripcion: "Pedal de TATSoul para máquinas de tatuar, con cable o inalámbrico." → "Pedal TATSoul Gen 2 Premium."
- variantes: ["con cable o inalámbrico"] → ["color"]

## pedal-critical (verificada)
- Sumi: Aclarar que el Connect Foot Switch funciona con baterías Critical Connect.
- nombre: "Pedal" → "Critical Connect Foot Switch"
- marca: "Critical" → "Critical Tattoo"
- descripcion: "Pedal de Critical para máquinas de tatuar, con cable o inalámbrico." → "Pedal inalámbrico Critical Connect para baterías Critical, con modo continuo y momentáneo."
- variantes: ["con cable o inalámbrico"] → ["cantidad"]

## cable-rca-o-clip-cord-ez (verificada)
- Sumi: Sin errores; agregar largo (6 ft).
- nombre: "Cable RCA o clip cord" → "Cables EZ RCA y clip cord"
- marca: "EZ" → "EZ Tattoo"
- descripcion: "Cable de conexión EZ, en clip cord o RCA." → "Cables EZ RCA y clip cord de 6 pies, más adaptadores RCA a jack 6.3 mm."
- variantes: ["tipo de conector (clip cord o RCA)"] → ["tipo de cable"]

## cable-rca-o-clip-cord-critical (verificada)
- nombre: "Cable RCA o clip cord" → "Critical Standard 90 degree RCA Cord"
- marca: "Critical" → "Critical Tattoo"
- descripcion: "Cable de conexión Critical, en clip cord o RCA." → "Cable RCA Critical a 90° con plug mono de 1/4 de pulgada."
- variantes: ["tipo de conector (clip cord o RCA)"] → ["cantidad"]

## cartuchos-de-micropigmentacion-biomaser (parcial)
- Sumi: Agregar «línea» (Pinky Pro, Pinky Ultra, Misty, BMX Screw) a variantes; BMX es otro sistema.
- nombre: "Cartuchos de micropigmentación" → "Biomaser Pinky, Misty y BMX Screw"
- descripcion: "Cartuchos de micropigmentación (PMU) de Biomaser." → "Cartuchos de PMU Biomaser en líneas Pinky, Misty y BMX Screw. Dinos línea y configuración."
- variantes: ["configuración", "calibre o tamaño"] → ["línea", "configuración"]

## cartuchos-de-micropigmentacion-mast-pmu (parcial)
- nombre: "Cartuchos de micropigmentación" → "MAST PRO PMU Cartridge Needles"
- descripcion: "Cartuchos de micropigmentación (PMU) de Mast PMU." → "Cartuchos de PMU Mast Pro y Ocean Heart Titanium en caja de 20."
- variantes: ["configuración", "calibre o tamaño"] → ["línea", "configuración", "calibre"]

## cartuchos-de-micropigmentacion-tina-davies (verificada)
- Sumi: Nombre oficial: «PIXL Needle Cartridges».
- nombre: "Cartuchos de micropigmentación" → "Tina Davies PIXL Needle Cartridges"
- descripcion: "Cartuchos de micropigmentación (PMU) de Tina Davies." → "Cartuchos PIXL de Tina Davies para PMU, en caja de 10, con punta no-drip."
- variantes: ["configuración", "calibre o tamaño"] → ["configuración", "calibre"]

## pigmentos-para-cejas-labios-y-delineado-perma-blend (parcial)
- Sumi: Agregar línea (Brow Shades, Lip, LUXE, Evenflo).
- nombre: "Pigmentos para cejas, labios y delineado" → "Perma Blend PMU Pigments"
- descripcion: "Pigmentos de Perma Blend para micropigmentación de cejas, labios y delineado." → "Pigmentos Perma Blend para cejas, labios y delineado; dinos el tono."

## pigmentos-para-cejas-labios-y-delineado-tina-davies (parcial)
- Sumi: «cejas, labios y delineado»: [DUDA] no se vieron pigmentos de delineado propios de Tina Davies.
- nombre: "Pigmentos para cejas, labios y delineado" → "Tina Davies Pigments"
- descripcion: "Pigmentos de Tina Davies para micropigmentación de cejas, labios y delineado." → "Pigmentos Tina Davies para cejas y labios, en botellas de 0.5 fl oz y colecciones."

## pigmentos-para-cejas-labios-y-delineado-li-pigments (parcial)
- Sumi: La marca dice que no recomienda mezclar sus pigmentos con otras marcas: tomarlo en cuenta en complementarios.
- nombre: "Pigmentos para cejas, labios y delineado" → "Li Pigments"
- descripcion: "Pigmentos de Li Pigments para micropigmentación de cejas, labios y delineado." → "Pigmentos Li Pigments para cejas, delineado y labios."

## hojas-de-microblading-tina-davies (parcial)
- Sumi: CORREGIR: «U o flex»; «flex» no aparece en la web oficial.
- nombre: "Hojas de microblading" → "Tina Davies Disposable Microblades"
- descripcion: "Hojas de microblading de Tina Davies." → "Microblades desechables Tina Davies en seis formas."
- variantes: ["forma de la hoja (por ejemplo U o flex)", "cantidad"] → ["forma de la hoja", "cantidad"]

## maquina-para-micropigmentacion-microbeau (verificada)
- Sumi: Agregar modelos (el catálogo no trae).
- nombre: "Máquina para micropigmentación" → "Microbeau E.L.B., Flux Mini, Xion S y Bellar Air"
- descripcion: "Máquinas para micropigmentación (PMU) de Microbeau." → "Máquinas de PMU Microbeau: E.L.B., Flux Mini, Xion S y Bellar Air."
- modelos: null → ["E.L.B.", "Flux Mini", "Xion S", "Bellar Air"]

## maquina-para-micropigmentacion-bronc-pmu (verificada)
- Sumi: Marca: «Bronc» (no «Bronc PMU»); modelo «V4».
- nombre: "Máquina para micropigmentación" → "BRONC V4 Tattoo and PMU Lightweight Pen"
- marca: "Bronc PMU" → "Bronc"
- descripcion: "Máquinas para micropigmentación (PMU) de Bronc PMU." → "BRONC V4, pen ligera de 79 g para PMU y tatuaje, con cable."
- variantes: ["modelo"] → ["carrera (3.2 o 3.5 mm)"]
- modelos: null → ["V4"]

