<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Windows 2000/ME Mini OS</title>
    <style>
        * { box-sizing: border-box; font-family: "Tahoma", "Arial", sans-serif; font-size: 11px; }
        body, html { margin: 0; padding: 0; height: 100%; overflow: hidden; background-color: #3b5e94; user-select: none; }
        
        /* Escritorio */
        #desktop { width: 100%; height: calc(100% - 28px); position: relative; padding: 10px; display: flex; flex-direction: column; gap: 12px; align-content: flex-start; flex-wrap: wrap; }
        .welcome-title { position: absolute; top: 10px; right: 15px; color: #ffffff; font-size: 16px; font-weight: bold; text-shadow: 1px 1px 2px #000; pointer-events: none; }
        
        /* Iconos Reales Estilo Win ME / 2000 */
        .icon { width: 70px; text-align: center; color: white; cursor: pointer; display: flex; flex-direction: column; align-items: center; gap: 3px; }
        .icon img { width: 32px; height: 32px; image-rendering: pixelated; }
        .icon span { text-shadow: 1px 1px 1px black; font-size: 11px; line-height: 12px; }

        /* Ventanas Mini */
        .window { position: absolute; background: #d4d0c8; border: 2px solid; border-color: #fff #404040 #404040 #fff; box-shadow: inset 1px 1px #dfdeb7, inset -1px -1px #0a0a0a; padding: 2px; display: none; flex-direction: column; z-index: 10; }
        .window-header { background: linear-gradient(90deg, #000080, #1084d0); color: white; padding: 2px 4px; font-weight: bold; display: flex; justify-content: space-between; align-items: center; cursor: move; }
        .window-buttons { display: flex; gap: 2px; }
        .win-btn { background: #d4d0c8; border: 1px solid; border-color: #fff #404040 #404040 #fff; min-width: 14px; height: 14px; font-size: 9px; font-weight: bold; color: black; text-align: center; line-height: 10px; cursor: pointer; padding: 0; }
        .win-btn:active { border-color: #404040 #fff #fff #404040; padding-top: 1px; padding-left: 1px; }
        .window-body { padding: 4px; flex-grow: 1; background: #d4d0c8; overflow: auto; }

        /* Barra de Tareas */
        #taskbar { position: absolute; bottom: 0; left: 0; width: 100%; height: 28px; background: #d4d0c8; border-top: 2px solid #fff; display: flex; align-items: center; padding: 2px; z-index: 9999; }
        #start-button { background: #d4d0c8; border: 2px solid; border-color: #fff #404040 #404040 #fff; font-weight: bold; display: flex; align-items: center; gap: 3px; padding: 1px 4px; cursor: pointer; height: 20px; }
        #clock { margin-left: auto; border: 2px solid; border-color: #404040 #fff #fff #404040; padding: 2px 6px; background: #d4d0c8; height: 20px; display: flex; align-items: center; }

        /* Aplicaciones */
        textarea.notepad-text { width: 100%; height: 100%; resize: none; border: 2px solid; border-color: #404040 #fff #fff #404040; background: white; padding: 2px; outline: none; font-family: Courier New, monospace; }
        .calc-screen { width: 100%; height: 24px; background: white; border: 2px solid; border-color: #404040 #fff #fff #404040; text-align: right; padding: 3px; font-size: 14px; font-family: monospace; margin-bottom: 4px; }
        .calc-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 3px; }
        
        /* Internet Explorer */
        .ie-bar { display: flex; gap: 3px; margin-bottom: 4px; background: #d4d0c8; padding: 2px; align-items: center; border-bottom: 1px solid #808080; }
        .ie-bar select { flex-grow: 1; border: 2px solid; border-color: #404040 #fff #fff #404040; height: 20px; }
        .retro-web { background: white; color: black; border: 2px solid; border-color: #404040 #fff #fff #404040; padding: 8px; height: 180px; overflow-y: auto; font-family: Times New Roman, serif; }
        .back-btn { background: #e0e0e0; border: 1px solid #808080; padding: 2px 6px; cursor: pointer; color: blue; font-weight: bold; text-decoration: underline; margin-bottom: 5px; display: inline-block; }

        /* Snake */
        #snake-canvas { background: #000; display: block; margin: 0 auto; border: 2px solid #404040; }
        
        /* Estilos Completos Paint Mini */
        .paint-container { display: flex; flex-direction: column; background: #d4d0c8; height: 100%; }
        .paint-toolbar { display: flex; gap: 4px; align-items: center; background: #d4d0c8; padding: 3px; border-bottom: 1px solid #808080; flex-wrap: wrap; }
        .paint-tool-btn { background: #d4d0c8; border: 1px solid; border-color: #fff #404040 #404040 #fff; padding: 2px 4px; cursor: pointer; font-size: 10px; font-weight: bold; display: flex; align-items: center; gap: 2px; }
        .paint-tool-btn.active { border-color: #404040 #fff #fff #404040; background: #e0e0e0; }
        .paint-palette { display: flex; gap: 3px; background: #d4d0c8; padding: 4px; border-top: 1px solid #808080; align-items: center; }
        .color-box { width: 14px; height: 14px; border: 1px solid #404040; cursor: pointer; }
        .color-box.selected { outline: 1px solid white; border: 1px solid black; }
        
        /* Galería interna de archivos guardados */
        .paint-gallery { background: #fff; border: 2px solid; border-color: #404040 #fff #fff #404040; margin: 2px 4px 4px 4px; height: 40px; display: flex; gap: 6px; padding: 3px; overflow-x: auto; align-items: center; }
        .gallery-item { background: #e0e0e0; border: 1px solid #808080; padding: 2px 4px; cursor: pointer; display: flex; align-items: center; gap: 3px; white-space: nowrap; max-height: 30px; }
        .gallery-item:hover { background: #fff; }
    </style>
</head>
<body>

<div id="desktop">
    <div class="welcome-title">Bienvenido a su sistema operativo de Windows 2000s</div>

    <!-- Iconos Escritorio -->
    <div class="icon" onclick="openWindow('win-ie')">
        <img src="https://win98icons.alexmeub.com/icons/png/msie2-2.png" alt="IE ME">
        <span>Internet Explorer</span>
    </div>
    <div class="icon" onclick="openWindow('win-notepad')">
        <img src="https://win98icons.alexmeub.com/icons/png/notepad-0.png" alt="Notepad">
        <span>Bloc de Notas</span>
    </div>
    <div class="icon" onclick="openWindow('win-paint')">
        <img src="https://win98icons.alexmeub.com/icons/png/paint_file-2.png" alt="Paint">
        <span>Paint Mini</span>
    </div>
    <div class="icon" onclick="openWindow('win-calc')">
        <img src="https://win98icons.alexmeub.com/icons/png/calculator-0.png" alt="Calc">
        <span>Calculadora</span>
    </div>
    <div class="icon" onclick="openWindow('win-snake')">
        <img src="https://win98icons.alexmeub.com/icons/png/joystick-0.png" alt="Snake">
        <span>Snake 2000</span>
    </div>
</div>

<!-- VENTANA: INTERNET EXPLORER -->
<div id="win-ie" class="window" style="width: 460px; height: 270px; top: 40px; left: 60px;">
    <div class="window-header" onmousedown="dragStart(event, 'win-ie')">
        <span>Internet Explorer 6.0</span>
        <div class="window-buttons"><button class="win-btn" onclick="closeWindow('win-ie')">X</button></div>
    </div>
    <div id="ie-search-zone">
        <div class="ie-bar">
            <span>Buscar:</span>
            <select id="ie-60-options"></select>
            <button class="win-btn" style="padding: 0 8px; height: 20px;" onclick="executeIESearch()">Ir</button>
        </div>
        <div class="window-body" style="background: #fff; height: 195px; border: 2px solid; border-color: #404040 #fff #fff #404040;">
            <div style="padding:10px; text-align:center;">
                <h2 style="color:#000080; font-family: 'Impact', sans-serif; margin:5px 0;">¡BIENVENIDO AL BUSCADOR 2000!</h2>
                <p>Selecciona una de las 60 tendencias históricas más consultadas en Wikipedia al inicio del milenio.</p>
                <img src="https://win98icons.alexmeub.com/icons/png/world-0.png" style="width:32px;">
            </div>
        </div>
    </div>
    <div id="ie-web-zone" style="display:none;">
        <div class="ie-bar">
            <button class="back-btn" onclick="backToIESearch()">← Volver a las 60 opciones de búsqueda</button>
        </div>
        <div class="retro-web" id="ie-web-content"></div>
    </div>
</div>

<!-- VENTANA: BLOC DE NOTAS -->
<div id="win-notepad" class="window" style="width: 300px; height: 200px; top: 70px; left: 120px;">
    <div class="window-header" onmousedown="dragStart(event, 'win-notepad')">
        <span>Notepad</span>
        <div class="window-buttons"><button class="win-btn" onclick="closeWindow('win-notepad')">X</button></div>
    </div>
    <div class="window-body" style="height: calc(100% - 20px); padding: 0;">
        <textarea class="notepad-text" placeholder="Documento de texto..."></textarea>
    </div>
</div>

<!-- VENTANA: PAINT MINI -->
<div id="win-paint" class="window" style="width: 360px; height: 300px; top: 30px; left: 150px;">
    <div class="window-header" onmousedown="dragStart(event, 'win-paint')">
        <span>Paint Mini</span>
        <div class="window-buttons"><button class="win-btn" onclick="closeWindow('win-paint')">X</button></div>
    </div>
    <div class="window-body" style="padding: 0;">
        <div class="paint-container">
            <!-- Barra superior con herramientas -->
            <div class="paint-toolbar">
                <button class="paint-tool-btn active" id="tool-pencil" onclick="setPaintTool('pencil')">✏️ Lápiz</button>
                <button class="paint-tool-btn" id="tool-brush" onclick="setPaintTool('brush')">🖌️ Pincel</button>
                <button class="paint-tool-btn" id="tool-eraser" onclick="setPaintTool('eraser')">🧽 Goma</button>
                <button class="paint-tool-btn" id="tool-bucket" onclick="setPaintTool('bucket')">🪣 Rellenar</button>
                <select id="paint-size" onchange="updatePaintSize()" style="height:18px; font-size:10px;">
                    <option value="2">1px</option>
                    <option value="5" selected>3px</option>
                    <option value="9">6px</option>
                    <option value="15">10px</option>
                </select>
                <div style="border-left: 1px solid #808080; height: 16px; margin: 0 4px;"></div>
                <button class="paint-tool-btn" onclick="savePaintToSystem()" style="color: darkgreen;">💾 Guardar</button>
                <button class="paint-tool-btn" onclick="clearCanvasInstantly()" style="color: darkred;">❌ Borrar</button>
            </div>
            
            <canvas id="paint-canvas" width="345" height="155" style="background:white; border:2px solid; border-color:#404040 #fff #fff #404040; cursor:crosshair; margin:2px auto; display:block;"></canvas>
            
            <!-- Paleta de colores -->
            <div class="paint-palette">
                <div class="color-box selected" style="background:black;" onclick="changePaintColor('black', this)"></div>
                <div class="color-box" style="background:red;" onclick="changePaintColor('red', this)"></div>
                <div class="color-box" style="background:blue;" onclick="changePaintColor('blue', this)"></div>
                <div class="color-box" style="background:green;" onclick="changePaintColor('green', this)"></div>
                <div class="color-box" style="background:yellow;" onclick="changePaintColor('yellow', this)"></div>
                <div class="color-box" style="background:purple;" onclick="changePaintColor('purple', this)"></div>
                <div class="color-box" style="background:orange;" onclick="changePaintColor('orange', this)"></div>
                <div class="color-box" style="background:cyan;" onclick="changePaintColor('cyan', this)"></div>
                <span style="margin-left:4px; font-size:10px; font-weight:bold;" id="current-color-text">Negro</span>
            </div>

            <!-- Archivos guardados en el sistema -->
            <div style="padding: 2px 6px 0 6px; font-weight: bold; font-size: 10px; color: #404040;">Dibujos Guardados en Sistema:</div>
            <div class="paint-gallery" id="paint-file-gallery">
                <span style="color:#808080; font-style:italic; padding-left:5px;" id="no-files-text">Ningún archivo guardado aún...</span>
            </div>
        </div>
    </div>
</div>

<!-- VENTANA: CALCULADORA -->
<div id="win-calc" class="window" style="width: 160px; top: 100px; left: 220px;">
    <div class="window-header" onmousedown="dragStart(event, 'win-calc')">
        <span>Calc</span>
        <div class="window-buttons"><button class="win-btn" onclick="closeWindow('win-calc')">X</button></div>
    </div>
    <div class="window-body">
        <div class="calc-screen" id="calc-display">0</div>
        <div class="calc-grid">
            <button class="win-btn" onclick="pressCalc('7')">7</button>
            <button class="win-btn" onclick="pressCalc('8')">8</button>
            <button class="win-btn" onclick="pressCalc('9')">9</button>
            <button class="win-btn" onclick="pressCalc('/')">/</button>
            <button class="win-btn" onclick="pressCalc('4')">4</button>
            <button class="win-btn" onclick="pressCalc('5')">5</button>
            <button class="win-btn" onclick="pressCalc('6')">6</button>
            <button class="win-btn" onclick="pressCalc('*')">*</button>
            <button class="win-btn" onclick="pressCalc('1')">1</button>
            <button class="win-btn" onclick="pressCalc('2')">2</button>
            <button class="win-btn" onclick="pressCalc('3')">3</button>
            <button class="win-btn" onclick="pressCalc('-')">-</button>
            <button class="win-btn" onclick="pressCalc('0')">0</button>
            <button class="win-btn" onclick="pressCalc('.')">.</button>
            <button class="win-btn" onclick="clearCalc()">C</button>
            <button class="win-btn" onclick="pressCalc('+')">+</button>
            <button class="win-btn" style="grid-column: span 4;" onclick="evalCalc()">=</button>
        </div>
    </div>
</div>

<!-- VENTANA: SNAKE CLASSIC -->
<div id="win-snake" class="window" style="width: 240px; top: 50px; left: 190px;">
    <div class="window-header" onmousedown="dragStart(event, 'win-snake')">
        <span>Snake 2000</span>
        <div class="window-buttons"><button class="win-btn" onclick="closeWindow('win-snake'); stopSnake();">X</button></div>
    </div>
    <div class="window-body" style="background:#111; padding: 2px; position:relative;">
        <canvas id="snake-canvas" width="220" height="200"></canvas>
        <div id="snake-gameover-overlay" style="display:none; position:absolute; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.9); color:red; flex-direction:column; justify-content:center; align-items:center; font-family:monospace; font-weight:bold; text-align:center;">
            <div>HAS PERDIDO</div>
            <div style="color:white; margin-top:5px;">Pulsa R para reiniciar</div>
        </div>
        <div style="color:lime; text-align:center; font-family:monospace; margin-top:3px; font-size:10px;">
            Pts: <span id="snake-score">0</span> | Flechas Dirección
        </div>
    </div>
</div>

<!-- BARRA DE TAREAS -->
<div id="taskbar">
    <div id="start-button">
        <img src="https://win98icons.alexmeub.com/icons/png/windows-0.png" style="width:14px;height:14px;">
        Inicio
    </div>
    <div id="clock">12:00 PM</div>
</div>

<script>
    // Reloj
    function updateClock() {
        const now = new Date();
        document.getElementById('clock').innerText = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    }
    setInterval(updateClock, 1000); updateClock();

    // Base de Datos de Búsquedas (60 Elementos)
    const searchesData = [
        { q: "Napster", c: "Napster fue el pionero de las redes P2P para compartir archivos MP3 creado por Shawn Fanning en 1999. Transformó por completo la industria de la música permitiendo descargas gratuitas antes de ser cerrado por demandas de derechos de autor en 2001." },
        { q: "MSN Messenger", c: "Lanzado por Microsoft, se convirtió en el rey de la mensajería instantánea de los 2000s. Famoso por sus estados musicales, zumbidos que hacían temblar la pantalla y emoticonos animados personalizados." },
        { q: "Britney Spears", c: "La indiscutible 'Princesa del Pop' dominó por completo los motores de búsqueda de principios de década tras el lanzamiento de álbumes masivos como 'Oops!... I Did It Again' (2000) y 'Britney' (2001)." },
        { q: "Efecto Y2K", c: "El pánico informático global del año 2000. Se temía que los sistemas computacionales colapsaran en el cambio de año debido al formato de fecha de dos dígitos, impulsando enormes inversiones en mantenimiento tecnológico." },
        { q: "Nokia 3310", c: "Celular icónico lanzado en el año 2000. Legendario en la cultura popular de internet debido a su extrema durabilidad física, batería de larguísima duración y por incluir el adictivo juego de la serpiente (Snake II)." },
        { q: "Google", c: "Durante los primeros años de los 2000, Google superó a gigantes establecidos como Yahoo y Altavista gracias a su algoritmo PageRank, ofreciendo un diseño de interfaz minimalista y resultados ultra veloces." },
        { q: "The Matrix", c: "La obra maestra de ciencia ficción de las hermanas Wachowski revolucionó el cine en el cambio de milenio con sus efectos de 'efecto bala' (bullet time) y discusiones filosóficas sobre la realidad virtual." },
        { q: "Eminem", c: "El rapero rompió récords históricos de ventas en el año 2000 con 'The Marshall Mathers LP', generando masivos debates culturales en la televisión por la crudeza e irreverencia de sus letras líricas." },
        { q: "Minijuegos Flash", c: "Portales web impulsados por Macromedia Flash Player que dominaron las horas de ocio escolar. Albergaban miles de juegos interactivos vectoriales livianos que cargaban directo en el navegador." },
        { q: "Shakira", c: "La artista colombiana dio su histórico salto al mercado angloparlante en 2001 con el álbum 'Servicio de Lavandería' (Laundry Service), liderado por el éxito mundial 'Whenever, Wherever'." },
        { q: "Ares Galaxy", c: "Programa P2P desarrollado en 2002 que heredó el trono de Napster y Kazaa. Se volvió sumamente popular por sus veloces velocidades de descarga para música, videos .AVI y software." },
        { q: "Harry Potter", c: "La fiebre por el joven mago alcanzó su punto álgido con el estreno cinematográfico de 'Harry Potter y la piedra filosofal' en 2001, convirtiéndose rápidamente en un fenómeno global de taquilla." },
        { q: "Hi5", c: "Red social inmensamente popular en Latinoamérica y Europa central a mediados de los 2000. Permitía añadir fondos brillantes en HTML, barras de comentarios y calificar el perfil de tus amigos." },
        { q: "Fotolog", c: "La plataforma precursora de las redes visuales modernas. Limitaba a los usuarios comunes a subir estrictamente una sola foto al día, la cual era comentada (firmada) por su comunidad de amigos." },
        { q: "MySpace", c: "El gigante de las redes sociales entre 2005 y 2008. Se caracterizaba por permitir una personalización total del perfil mediante código CSS/HTML, reproducción de música automática y la gestión del 'Top 8' de amigos." },
        { q: "Wikipedia", c: "Fundada en enero de 2001 por Jimmy Wales y Larry Sanger como un proyecto experimental de enciclopedia libre basada en tecnología Wiki, desplazando progresivamente a las enciclopedias impresas y en CD-ROM." },
        { q: "Habbo Hotel", c: "Comunidad virtual lanzada en el año 2000 con gráficos isométricos estilo pixel-art. Los adolescentes creaban sus avatares, chateaban en salas públicas y decoraban habitaciones virtuales usando 'furnis'." },
        { q: "PlayStation 2", c: "Lanzada por Sony en el año 2000, se convirtió en la consola de videojuegos más vendida de todos los tiempos. Su éxito masivo se vio impulsado por su doble función como reproductor económico de películas en DVD." },
        { q: "El Señor de los Anillos", c: "La épica trilogía cinematográfica dirigida por Peter Jackson comenzó en 2001, redefiniendo el género de la fantasía en el cine moderno y ganando decenas de premios de la Academia." },
        { q: "Winamp", c: "El reproductor de audio por excelencia para sistemas operativos Windows en los 2000s. Célebre por sus ecualizadores avanzados, soporte nativo de plug-ins y su inmensa colección de 'skins' visuales." },
        { q: "Pokémon Oro y Plata", c: "La esperada segunda generación de la franquicia de Nintendo para Game Boy Color. Introdujo 100 nuevas criaturas, el ciclo de día/noche en tiempo real y la exploración de la región de Kanto." },
        { q: "Yahoo! Mail", c: "Uno de los servicios de correo web dominantes de la época. En los inicios del 2000 ofreciía un almacenamiento gratuito limitado a unos pocos megabytes, lo que obligaba a limpiar constantemente la bandeja." },
        { q: "Tonos Polifónicos", c: "Sustitutos de las melodías monofónicas simples en los celulares. Las empresas vendían composiciones instrumentales en formato MIDI enviando un SMS premium para personalizar el timbre del móvil." },
        { q: "Counter-Strike 1.6", c: "El videojuego de disparos táctico en primera persona por equipos que se convirtió en el rey indiscutible de los cibercafés (LAN houses) de principios y mediados de la década de los 2000." },
        { q: "Altavista", c: "Uno de los primeros y más grandes motores de búsqueda web en los años 90 y principios del 2000. Incorporaba el famoso sistema de traducción de idiomas Babel Fish antes de perder terreno ante Google." },
        { q: "Need for Speed", c: "La franquicia de carreras de EA alcanzó niveles de popularidad brutales con los lanzamientos de 'Underground' (2003) y 'Most Wanted' (2005), capitalizando la moda del tuning y las carreras nocturnas." },
        { q: "Dragon Ball AF", c: "Uno de los mitos y rumores más masivos de la historia del internet de los 2000s. Se trataba de una supuesta secuela falsa de Dragon Ball GT ilustrada por fans que se viralizó mediante cadenas y fotos falsas." },
        { q: "Terra Internet", c: "Portal web e importante proveedor de servicios de internet Dial-up (telefónico) y banda ancha ADSL en España y América Latina, fundamental en la masificación del acceso a la red." },
        { q: "GTA Vice City", c: "Lanzado por Rockstar Games en 2002, transportó a los jugadores a una detallada parodia de la Miami de 1986 repleta de luces de neón, música synth-pop y una memorable narrativa criminal protagonizada por Tommy Vercetti." },
        { q: "iPod", c: "Lanzado por Apple a finales de 2001 bajo el lema '1,000 canciones en tu bolsillo'. Su elegante diseño con rueda de clic revolucionó la distribución y el consumo legal de música digital." },
        { q: "Encarta", c: "La enciclopedia digital multimedia de Microsoft en CD-ROM y DVD que fue la herramienta de estudio escolar definitiva para millones de estudiantes antes de la consolidación total de internet." },
        { q: "Windows Me", c: "Lanzado en el año 2000, Windows Millennium Edition fue criticado ampliamente en la época por sus constantes problemas de estabilidad y pantallazos azules, acelerando la transición hacia Windows XP." },
        { q: "Kazaa", c: "Red de intercambio de archivos P2P de segunda generación que utilizaba el protocolo FastTrack. Fue sumamente popular entre 2001 y 2004 antes de verse plagada de adware y demandas legales." },
        { q: "ICQ", c: "Uno de los primeros programas de mensajería instantánea en internet. Su característico sonido de notificación de 'Uh-oh!' y su sistema de números de identificación (UIN) marcaron los inicios de la comunicación digital." },
        { q: "eBay", c: "La plataforma líder de comercio electrónico basada en subastas por internet experimentó una expansión masiva en el nuevo milenio, demostrando el enorme potencial comercial de la red de usuario a usuario." },
        { q: "Amazon", c: "Iniciada como una humilde librería en línea, a comienzos de la década de los 2000 sobrevivió a la burbuja de las puntocom y expandió agresivamente su catálogo hacia todo tipo de productos comerciales." },
        { q: "RealPlayer", c: "Reproductor multimedia pionero en la transmisión de contenidos de audio y video por streaming a través del internet de baja velocidad clásico, utilizando formatos altamente comprimidos." },
        { q: "Yahoo! Chat", c: "Salas de conversación grupales públicas divididas por temáticas, países e intereses que congregaron a millones de internautas diarios en los primeros años de la década." },
        { q: "Linux RedHat", c: "Una de las distribuciones comerciales pioneras de Linux que impulsó la adopción del software de código abierto en servidores corporativos a nivel mundial a inicios de siglo." },
        { q: "Doom 3", c: "Lanzado en 2004 por id Software, causó sensación tecnológica y búsquedas masivas debido a su revolucionario motor gráfico enfocado en luces dinámicas sombrías y terror claustrofóbico." },
        { q: "Linkin Park", c: "La banda de nu-metal irrumpió con fuerza descomunal gracias a su álbum debut 'Hybrid Theory' (2000), fusionando de manera perfecta guitarras pesadas, hip-hop y estribillos melódicos." },
        { q: "Gorillaz", c: "La primera banda virtual interactiva del planeta creada por Damon Albarn y Jamie Hewlett en 2001, cautivando al público con sus innovadores videoclips animados y mezclas de rock/hip-hop." },
        { q: "Star Wars Episodio II", c: "El ataque de los clones (2002) generó enormes debates y búsquedas en internet al ser una de las primeras grandes superproducciones de Hollywood filmadas enteramente de forma digital." },
        { q: "Nokia 5110", c: "Teléfono móvil icónico de finales de los 90 y principios de los 2000. Fue el primer dispositivo en popularizar masivamente el juego de la serpiente (Snake) en todo el mundo." },
        { q: "GIFs Animados", c: "La decoración indispensable para cualquier página web personal de la época. Los diseñadores llenaban la red con animaciones rústicas de llamas, banderas, buzones interactivos y barras de construcción." },
        { q: "GeoCities", c: "Servicio gratuito de hospedaje web adquirido por Yahoo donde los usuarios creaban sitios caseros organizados en 'barrios' temáticos según el tópico de su página web." },
        { q: "Lycos", c: "Uno de los motores de búsqueda y portales web más veteranos de internet que compitió fuertemente en el mercado publicitario multimedia a principios del nuevo milenio." },
        { q: "El Rincón del Vago", c: "Portal web de habla hispana fundado a finales de los 90 que se convirtió en el salvavidas estudiantil en los 2000s, reuniendo miles de trabajos, apuntes y exámenes compartidos." },
        { q: "mIRC", c: "Cliente de chat para el protocolo IRC inmensamente popular. Permitía a los usuarios conectarse a redes globales mediante comandos escritos en canales organizados con el símbolo numeral (#)." },
        { q: "Scream 3", c: "Estrenada en el año 2000, cerró la trilogía original de terror slasher de Wes Craven, atrayendo masivas búsquedas de cinéfilos ansiosos por teorizar sobre la identidad del asesino Ghostface." },
        { q: "Tamagotchi", c: "La mascota virtual de bolsillo de Bandai mantuvo una fuerte presencia digital a través de versiones mejoradas e imitaciones en línea interactivas durante los primeros años del 2000." },
        { q: "Intel Pentium 4", c: "La arquitectura de procesadores insignias de Intel lanzada a finales del año 2000, enfocada en alcanzar altas frecuencias de reloj medidas en Gigahertz (GHz) para el mercado hogareño." },
        { q: "WinZip", c: "La utilidad indispensable en cualquier computadora de la época para comprimir y descomprimir archivos pesados descargados de internet, famosa por sus recordatorios eternos de período de evaluación." },
        { q: "Beyoncé", c: "Tras liderar el exitoso grupo Destiny's Child, inició una meteórica y masiva carrera en solitario en 2003 con el aclamado lanzamiento de su álbum 'Dangerously in Love' y el single 'Crazy in Love'." },
        { q: "Avril Lavigne", c: "La cantautora canadiense irrumpió en 2002 con su álbum 'Let Go', popularizando la estética 'skater punk' entre el público adolescente de la época con himnos como 'Complicated' y 'Sk8er Boi'." },
        { q: "Backstreet Boys", c: "La icónica boy band estadounidense continuó arrastrando multitudes masivas en el cambio de milenio con giras mundiales gigantescas tras sus álbumes 'Millennium' y 'Black & Blue'." },
        { q: "Spider-Man", c: "La película dirigida por Sam Raimi en 2002 batió récords históricos de taquilla en su primer fin de semana, consolidando de forma definitiva la era dorada moderna del cine de superhéroes." },
        { q: "Shrek", c: "Producida por DreamWorks en 2001, esta irreverente comedia animada que parodiaba los cuentos de hadas tradicionales se convirtió en un gigantesco éxito crítico, comercial y cultural en la red." },
        { q: "WWE SmackDown", c: "El show de entretenimiento deportivo experimentó picos de audiencia globales masivos a principios de los 2000s gracias a figuras legendarias como The Rock, Stone Cold Steve Austin y Undertaker." },
        { q: "Macromedia Flash", c: "La suite de software indispensable para creators digitales y diseñadores en los 2000s, utilizada para dar vida a la gran mayoría de animaciones, menús interactivos y juegos multimedia de la web clásica." }
    ];

    const selectIE = document.getElementById('ie-60-options');
    searchesData.forEach((item, index) => {
        let opt = document.createElement('option'); opt.value = index;
        opt.text = `${index + 1}. Wikipedia: ${item.q}`; selectIE.add(opt);
    });

    function executeIESearch() {
        const index = selectIE.value; const data = searchesData[index];
        document.getElementById('ie-search-zone').style.display = 'none';
        document.getElementById('ie-web-zone').style.display = 'block';
        document.getElementById('ie-web-content').innerHTML = `
            <h2 style="color:#000080; font-family:Times New Roman; border-bottom:2px solid #000080; margin-top:0;">${data.q} — Wikipedia (Retro)</h2>
            <p style="font-size:12px; line-height:1.4; font-family: Times New Roman, serif;">${data.c}</p>
        `;
    }
    function backToIESearch() {
        document.getElementById('ie-web-zone').style.display = 'none';
        document.getElementById('ie-search-zone').style.display = 'block';
    }

    // Manejo de Ventanas
    let activeWindow = null; let offsetX, offsetY;
    function openWindow(id) {
        const win = document.getElementById(id); win.style.display = 'flex';
        document.querySelectorAll('.window').forEach(w => w.style.zIndex = 10);
        win.style.zIndex = 100;
        if(id === 'win-snake') startSnake();
    }
    function closeWindow(id) { document.getElementById(id).style.display = 'none'; }
    function dragStart(e, id) {
        activeWindow = document.getElementById(id);
        document.querySelectorAll('.window').forEach(w => w.style.zIndex = 10);
        activeWindow.style.zIndex = 100;
        offsetX = e.clientX - activeWindow.offsetLeft; offsetY = e.clientY - activeWindow.offsetTop;
        document.addEventListener('mousemove', dragMove); document.addEventListener('mouseup', dragEnd);
    }
    function dragMove(e) { if (activeWindow) { activeWindow.style.left = (e.clientX - offsetX) + 'px'; activeWindow.style.top = (e.clientY - offsetY) + 'px'; } }
    function dragEnd() { activeWindow = null; document.removeEventListener('mousemove', dragMove); }

    // Calculadora
    let calcExpr = "";
    function pressCalc(val) { calcExpr += val; document.getElementById('calc-display').innerText = calcExpr; }
    function clearCalc() { calcExpr = ""; document.getElementById('calc-display').innerText = "0"; }
    function evalCalc() {
        try { calcExpr = eval(calcExpr).toString(); document.getElementById('calc-display').innerText = calcExpr; } 
        catch { document.getElementById('calc-display').innerText = "Error"; calcExpr = ""; }
    }

    // --- LÓGICA DE PAINT MINI ---
    const pCanvas = document.getElementById('paint-canvas');
    const pCtx = pCanvas.getContext('2d');
    let painting = false;
    let paintColor = 'black';
    let currentTool = 'pencil';
    let brushSize = 5;
    
    // Memoria del sistema virtual para guardar dibujos
    let savedDrawings = {}; 

    pCanvas.addEventListener('mousedown', (e) => { 
        if (currentTool === 'bucket') {
            fillCanvas();
        } else {
            painting = true; 
            drawPaint(e); 
        }
    });
    pCanvas.addEventListener('mouseup', () => { painting = false; pCtx.beginPath(); });
    pCanvas.addEventListener('mousemove', drawPaint);

    function drawPaint(e) {
        if (!painting || currentTool === 'bucket') return;
        const rect = pCanvas.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        pCtx.lineWidth = brushSize;
        pCtx.lineCap = 'round';
        pCtx.lineJoin = 'round';

        if (currentTool === 'eraser') {
            pCtx.strokeStyle = 'white';
        } else {
            pCtx.strokeStyle = paintColor;
        }

        pCtx.lineTo(x, y);
        pCtx.stroke();
        pCtx.beginPath();
        pCtx.moveTo(x, y);
    }

    function setPaintTool(tool) {
        currentTool = tool;
        document.querySelectorAll('.paint-tool-btn').forEach(btn => btn.classList.remove('active'));
        const targetBtn = document.getElementById(`tool-${tool}`);
        if(targetBtn) targetBtn.classList.add('active');
    }

    function changePaintColor(color, element) {
        paintColor = color;
        const colorNames = { black: 'Negro', red: 'Rojo', blue: 'Azul', green: 'Verde', yellow: 'Amarillo', purple: 'Púrpura', orange: 'Naranja', cyan: 'Celeste' };
        document.getElementById('current-color-text').innerText = colorNames[color];
        document.querySelectorAll('.color-box').forEach(box => box.classList.remove('selected'));
        element.classList.add('selected');
    }

    function updatePaintSize() {
        brushSize = parseInt(document.getElementById('paint-size').value);
    }

    function fillCanvas() {
        pCtx.fillStyle = paintColor;
        pCtx.fillRect(0, 0, pCanvas.width, pCanvas.height);
    }

    // NUEVO: Borrado instantáneo sin confirmaciones
    function clearCanvasInstantly() {
        pCtx.clearRect(0, 0, pCanvas.width, pCanvas.height);
    }

    // NUEVO: Guardar en la misma página (Memoria del Mini OS)
    function savePaintToSystem() {
        const name = prompt("¿Con qué nombre deseas guardar este dibujo en el sistema?", "dibujo1");
        if (!name) return; // Si cancela o está vacío
        
        // Guardamos el estado de los pixeles actuales en la memoria interna
        savedDrawings[name] = pCanvas.toDataURL();
        updateGalleryUI();
    }

    // Actualiza visualmente la lista de ficheros dentro de Paint
    function updateGalleryUI() {
        const gallery = document.getElementById('paint-file-gallery');
        gallery.innerHTML = '';
        
        const keys = Object.keys(savedDrawings);
        if(keys.length === 0) {
            gallery.innerHTML = '<span style="color:#808080; font-style:italic; padding-left:5px;">Ningún archivo guardado aún...</span>';
            return;
        }
        
        keys.forEach(name => {
            const item = document.createElement('div');
            item.className = 'gallery-item';
            item.innerHTML = `📄 <span>${name}.bmp</span>`;
            item.onclick = () => loadPaintFromSystem(name);
            gallery.appendChild(item);
        });
    }

    // Cargar dibujo guardado desde la página al lienzo
    function loadPaintFromSystem(name) {
        const dataURL = savedDrawings[name];
        if(!dataURL) return;
        const img = new Image();
        img.onload = function() {
            pCtx.clearRect(0, 0, pCanvas.width, pCanvas.height);
            pCtx.drawImage(img, 0, 0);
        };
        img.src = dataURL;
    }

    // --- SNAKE GAME ---
    const canvas = document.getElementById('snake-canvas'); const ctx = canvas.getContext('2d');
    let snake, food, dx, dy, score, snakeInterval, isGameOver = false;
    function startSnake() {
        isGameOver = false; document.getElementById('snake-gameover-overlay').style.display = 'none';
        clearInterval(snakeInterval); snake = [{x: 40, y: 40}, {x: 30, y: 40}, {x: 20, y: 40}];
        dx = 10; dy = 0; score = 0; document.getElementById('snake-score').innerText = score;
        genFood(); snakeInterval = setInterval(mainSnake, 120);
    }
    function stopSnake() { clearInterval(snakeInterval); }
    function mainSnake() {
        if (checkGameOver()) { clearInterval(snakeInterval); isGameOver = true; document.getElementById('snake-gameover-overlay').style.display = 'flex'; return; }
        ctx.fillStyle = "black"; ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = 'red'; ctx.fillRect(food.x, food.y, 8, 8);
        const head = {x: snake[0].x + dx, y: snake[0].y + dy}; snake.unshift(head);
        if (head.x === food.x && head.y === food.y) { score += 10; document.getElementById('snake-score').innerText = score; genFood(); } else { snake.pop(); }
        ctx.fillStyle = 'lime'; snake.forEach(p => ctx.fillRect(p.x, p.y, 8, 8));
    }
    function genFood() { food = { x: Math.floor(Math.random() * 21) * 10, y: Math.floor(Math.random() * 19) * 10 }; }
    function checkGameOver() {
        const head = snake[0];
        return head.x < 0 || head.x >= canvas.width || head.y < 0 || head.y >= canvas.height || snake.slice(1).some(p => p.x === head.x && p.y === head.y);
    }
    window.addEventListener('keydown', e => {
        if(isGameOver && (e.key === "r" || e.key === "R")) { startSnake(); return; }
        if(e.key === "ArrowUp" && dy === 0) { dx = 0; dy = -10; e.preventDefault(); }
        if(e.key === "ArrowDown" && dy === 0) { dx = 0; dy = 10; e.preventDefault(); }
        if(e.key === "ArrowLeft" && dx === 0) { dx = -10; dy = 0; e.preventDefault(); }
        if(e.key === "ArrowRight" && dx === 0) { dx = 10; dy = 0; e.preventDefault(); }
    });
</script>
</body>
</html>
