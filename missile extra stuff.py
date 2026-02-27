import setuptools
import pkg_resources


#5️⃣ Turbulence Field (Wave Motion)

#Inside loop:

import math

if disturbance_name == "Turbulence Field" and force_timer > 0:
    rocket_y += math.sin(pygame.time.get_ticks() * 0.01) * 2

#Now missile oscillates smoothly.

#3️⃣ Sensor Noise Spike (Shaking Effect)

#Instead of moving missile, shake the screen slightly:

#Inside drawing part:

shake_offset_x = random.randint(-3, 3) if disturbance_name == "Sensor Noise Spike" else 0
shake_offset_y = random.randint(-3, 3) if disturbance_name == "Sensor Noise Spike" else 0

#Then draw missile using:

screen.blit(missile_img, (rocket_x - 20 + shake_offset_x,
                          rocket_y - 40 + shake_offset_y))

#This creates vibration effect.

'''''
✅ Step 1: Get Her Image

Use a professional portrait

Crop face only

Save as PNG/JPG

Name it:

sunita.png
✅ Step 2: Load Image

Add near missile image code:

sunita_img = pygame.image.load("sunita.png").convert_alpha()
sunita_img = pygame.transform.scale(sunita_img, (80, 80))
✅ Step 3: Show Her in Side Panel (BEST OPTION)

Inside your side panel drawing section:

screen.blit(sunita_img, (SIM_WIDTH + 110, 420))

Add label:

crew_text = font.render("Crew: Sunita Williams", True, (200,200,200))
screen.blit(crew_text, (SIM_WIDTH + 60, 390))

This looks clean, respectful, and professional.

If You Want a “Cockpit Feel”

Optional enhancement:

Add a small circular window on missile:

pygame.draw.circle(screen, (100,100,100), (rocket_x, rocket_y - 20), 8)

Final Pro Tip (Competition Level)

Rename panel section to:

CREW STATUS
Sunita Williams
Manual Override Authority

'''''''