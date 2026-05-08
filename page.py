import streamlit as st
import streamlit.components.v1 as components

# Configuración de la página para ocultar los bordes típicos y dar sensación de inmersión
st.set_page_config(page_title="UDAL | Urban Design Academic Labs", layout="wide", initial_sidebar_state="collapsed")

# Código de la Landing Page con Dark Patterns y Psicología del Consumidor
landing_page_html = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UDAL | Élite Urbana</title>
    <style>
        :root {
            --primary-black: #0a0a0a;
            --gold-accent: #d4af37;
            --alert-red: #ff3333;
            --text-light: #f4f4f4;
        }
        body {
            margin: 0;
            font-family: 'Helvetica Neue', Arial, sans-serif;
            background-color: var(--primary-black);
            color: var(--text-light);
            overflow-x: hidden;
        }
        /* Efecto Halo & Ruta Periférica: Visuales imponentes y minimalistas */
        .hero {
            height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            background: linear-gradient(rgba(0,0,0,0.8), rgba(0,0,0,0.9)), url('https://images.unsplash.com/photo-1556821840-3a63f95609a7?ixlib=rb-1.2.1&auto=format&fit=crop&w=1950&q=80') center/cover;
        }
        .logo {
            font-size: 1.5rem;
            letter-spacing: 10px;
            text-transform: uppercase;
            color: var(--gold-accent);
            margin-bottom: 20px;
        }
        .headline {
            font-size: 4rem;
            font-weight: 800;
            margin: 0 20px;
            /* Disonancia Cognitiva */
        }
        .sub-headline {
            font-size: 1.2rem;
            color: #aaa;
            margin: 20px 0;
            max-width: 600px;
        }
        /* Clickbaiting & Urgencia */
        .scarcity-bar {
            background-color: var(--alert-red);
            color: white;
            width: 100%;
            padding: 10px;
            text-align: center;
            font-weight: bold;
            position: fixed;
            top: 0;
            z-index: 100;
        }
        /* Señuelo (Decoy Effect) en Precios */
        .pricing-container {
            display: flex;
            justify-content: center;
            gap: 20px;
            padding: 50px 20px;
            background-color: #111;
        }
        .price-card {
            background: #222;
            padding: 40px;
            border-radius: 8px;
            text-align: center;
            width: 300px;
            border: 1px solid #333;
            transition: transform 0.3s;
        }
        .price-card.target {
            border: 2px solid var(--gold-accent);
            transform: scale(1.05);
            box-shadow: 0 0 20px rgba(212, 175, 55, 0.2);
        }
        .buy-btn {
            background: var(--gold-accent);
            color: black;
            border: none;
            padding: 15px 30px;
            font-size: 1.1rem;
            font-weight: bold;
            cursor: pointer;
            margin-top: 20px;
            width: 100%;
            text-transform: uppercase;
        }
        /* Dark Pattern: Confirmshaming Modal */
        .modal-overlay {
            display: none;
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.9);
            z-index: 1000;
            justify-content: center;
            align-items: center;
        }
        .modal-content {
            background: #1a1a1a;
            padding: 50px;
            border-radius: 10px;
            text-align: center;
            border: 1px solid var(--gold-accent);
            max-width: 400px;
        }
        .btn-yes {
            background: var(--gold-accent);
            color: black;
            padding: 15px 30px;
            border: none;
            font-weight: bold;
            cursor: pointer;
            width: 100%;
            margin-bottom: 15px;
            font-size: 1.1rem;
        }
        .btn-no {
            background: none;
            border: none;
            color: #555;
            text-decoration: underline;
            cursor: pointer;
            font-size: 0.8rem;
        }
    </style>
</head>
<body>

    <div class="scarcity-bar" id="urgency-bar">
        ALERTA: Solo quedan 3 unidades de la Edición "Zero-Day" | El carrito se vacía en <span id="timer">05:00</span>
    </div>

    <div class="hero">
        <div class="logo">UDAL Urban Design Academic Labs</div>
        <h1 class="headline">Tu intelecto es premium.<br>Tu ropa es un error de sintaxis.</h1>
        <p class="sub-headline">El 99% se conforma. El 1% domina el entorno. Descubre la hoodie de alta ingeniería diseñada exclusivamente para mentes de alto rendimiento.</p>
        <button class="buy-btn" style="width: auto;" onclick="scrollToPricing()">Reclamar mi Estatus</button>
    </div>

    <div class="pricing-container" id="pricing">
        <div class="price-card">
            <h3>Standard Lab</h3>
            <h2 style="color: #888;">$180 USD</h2>
            <p>Sudadera UDAL Básica</p>
            <p style="color: red; font-size: 0.8rem;">Sin acceso a preventas</p>
            <button class="buy-btn" style="background: #444; color: white;">Seleccionar</button>
        </div>
        
        <div class="price-card" style="opacity: 0.8;">
            <h3>Premium Lab</h3>
            <h2 style="color: #888;">$275 USD</h2>
            <p>Sudadera UDAL + Envío</p>
            <p>Empaque estándar</p>
            <button class="buy-btn" style="background: #444; color: white;">Seleccionar</button>
        </div>

        <div class="price-card target">
            <div style="background: var(--gold-accent); color: black; font-size: 0.7rem; font-weight: bold; padding: 5px; margin-bottom: 15px;">MÁS ELEGIDA POR LÍDERES</div>
            <h3>UDAL Élite Black</h3>
            <h2 style="color: var(--gold-accent);">$280 USD</h2>
            <p>Sudadera UDAL + Envío Prioritario</p>
            <p><strong>+ Acceso a la comunidad privada</strong></p>
            <p><strong>+ Empaque de lujo</strong></p>
            <button class="buy-btn">Añadir al Carrito</button>
        </div>
    </div>

    <div class="modal-overlay" id="exitModal">
        <div class="modal-content">
            <h2 style="color: var(--gold-accent);">¿Te vas a rendir tan fácil?</h2>
            <p>Te damos acceso VIP inmediato si completas tu pedido ahora mismo.</p>
            <button class="btn-yes" onclick="closeModal()">Sí, quiero elevar mi estatus</button>
            <button class="btn-no" onclick="closeModal()">No gracias, prefiero seguir vistiendo como alguien ordinario y pasar desapercibido.</button>
        </div>
    </div>

    <script>
        // Fake Timer (Urgencia)
        let time = 300;
        setInterval(() => {
            let minutes = Math.floor(time / 60);
            let seconds = time % 60;
            document.getElementById('timer').innerText = 
                `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
            if(time > 0) time--;
        }, 1000);

        // Smooth Scroll
        function scrollToPricing() {
            document.getElementById('pricing').scrollIntoView({ behavior: 'smooth' });
        }

        // Trigger Confirmshaming Dark Pattern cuando el usuario intenta "salir" (movimiento de mouse hacia arriba)
        let modalTriggered = false;
        document.addEventListener('mouseleave', function(e) {
            if(e.clientY < 0 && !modalTriggered) {
                document.getElementById('exitModal').style.display = 'flex';
                modalTriggered = true;
            }
        });

        // Autodisparar el modal a los 10 segundos (agresividad)
        setTimeout(() => {
            if(!modalTriggered) {
                document.getElementById('exitModal').style.display = 'flex';
                modalTriggered = true;
            }
        }, 10000);

        function closeModal() {
            document.getElementById('exitModal').style.display = 'none';
        }
    </script>
</body>
</html>
"""

# Renderizar en Streamlit
components.html(landing_page_html, height=950, scrolling=True)
