import random
from PIL import Image
from nicegui import ui

# 1. UN SDG Colors Setup
COLORS = [
    "#E5243B", "#DDA63A", "#4C9F38", "#C5192D", "#FF3A21",
    "#26BDE2", "#FCC30B", "#A21942", "#FD6925", "#DD1367",
    "#FD9D24", "#BF8B2E", "#3F7E44", "#0A97D9", "#56C02B",
    "#00689D", "#19486A"
]

# 2. Main Page Layout Styling
ui.query('body').style('background: #f4f7f6; display: flex; justify-content: center; align-items: center; min-height: 100vh; font-family: Arial, sans-serif;')

with ui.card().classes('p-8 items-center shadow-lg rounded-2xl bg-white'):
    
    # Custom CSS dynamically inject kar rahe hain spinner ki high-quality animation ke liye
    ui.add_head_html('''
        <style>
            .wheel-container { position: relative; width: 500px; height: 500px; }
            .wheel {
                width: 100%; height: 100%; border-radius: 50%;
                background: conic-gradient(
                    #E5243B 0deg 21.18deg, #DDA63A 21.18deg 42.35deg, #4C9F38 42.35deg 63.53deg,
                    #C5192D 63.53deg 84.71deg, #FF3A21 84.71deg 105.88deg, #26BDE2 105.88deg 127.06deg,
                    #FCC30B 127.06deg 148.24deg, #A21942 148.24deg 169.41deg, #FD6925 169.41deg 190.59deg,
                    #DD1367 190.59deg 211.76deg, #FD9D24 211.76deg 232.94deg, #BF8B2E 232.94deg 254.12deg,
                    #3F7E44 254.12deg 275.29deg, #0A97D9 275.29deg 296.47deg, #56C02B 296.47deg 317.65deg,
                    #00689D 317.65deg 338.82deg, #19486A 338.82deg 360deg
                );
                box-shadow: 0 12px 30px rgba(0,0,0,0.18);
            }
            .pointer {
                position: absolute; top: -15px; left: 50%; transform: translateX(-50%);
                width: 0; height: 0; border-left: 20px solid transparent; border-right: 20px solid transparent;
                border-top: 35px solid #009EDB; z-index: 10;
                filter: drop-shadow(0 3px 5px rgba(0,0,0,0.25));
            }
            .center-logo {
                position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
                width: 170px; height: 170px; background: white; border-radius: 50%;
                display: flex; align-items: center; justify-content: center;
                box-shadow: inset 0 0 12px rgba(0,0,0,0.12);
            }
            .center-logo img { max-width: 85%; max-height: 85%; object-fit: contain; }
        </style>
    ''')

    # 3. HTML Elements definition inside Python
    with ui.element('div').classes('wheel-container'):
        ui.element('div').classes('pointer')
        
        # Wheel container drawing all 17 slices and placing labels inside them
        with ui.element('div').classes('wheel') as wheel:
            # 1 to 17 number label slices par position karne ke liye
            for i in range(17):
                angle_deg = (i + 0.5) * (360.0 / 17.0)
                ui.label(str(i + 1)).style(
                    f'position: absolute; '
                    f'left: 50%; top: 50%; '
                    f'transform: translate(-50%, -50%) rotate({angle_deg}deg) translateY(-175px); '
                    f'color: white; font-weight: 900; font-size: 24px; '
                    f'text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.7);'
                )
        
        with ui.element('div').classes('center-logo'):
            import os
            if os.path.exists('YOUR_LOGO_HERE.png'):
                ui.image('YOUR_LOGO_HERE.png')
            else:
                ui.label('SDG').style('font-size: 32px; font-weight: 900; color: #19486A; font-family: "Arial Black", sans-serif;')

    ui.label('SUSTAINABLE DEVELOPMENT GOALS').classes('text-gray-500 font-bold tracking-wider mt-6 text-sm')
    
    # 4. Spin Logic Function
    current_rotation = 0

    def start_spin():
        global current_rotation
        spin_button.disable()
        spin_button.props('label="SPINNING..."')
        
        # 5 se 10 seconds ke darmiyan random time generate karein
        random_seconds = random.randint(5, 10)
        
        # Random degrees (minimum 4 poore chakkar + extra degrees)
        random_degrees = random.randint(1440, 3600)
        current_rotation += random_degrees
        
        # Python se direct browser ke CSS element ko control karna
        wheel.style(f'transition: transform {random_seconds}s cubic-bezier(0.1, 0.8, 0.1, 1); transform: rotate({current_rotation}deg);')
        
        # Jab spin khatam ho jaye toh button ko wapis normal karne ka timer
        ui.timer(random_seconds, lambda: (spin_button.enable(), spin_button.props('label="SPIN"')), once=True)

    # 5. Interactive Python Button
    spin_button = ui.button('SPIN', on_click=start_spin).props('rounded').classes('mt-4 px-8 bg-sky-500 text-white font-bold')

# Web Server Start karein
ui.run(title="UN SDG Web Spinner", port=8080)