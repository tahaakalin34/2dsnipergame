import pygame
import random
import asyncio
import platform
import os

# Pygame'i başlat
pygame.init()
pygame.mixer.init()

# Ekran ayarları
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sapanlı Kuş Avı")

# Renkler
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 180, 0)
BLUE = (30, 144, 255)
BROWN = (139, 69, 19)
SKY_BLUE = (135, 206, 235)

# Font ve saat
font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()
FPS = 60

# Sapan ayarları
SLINGSHOT_SIZE = 40

# Arka plan rengi
background_color = SKY_BLUE

# Sapan nişangahı oluşturma
def create_slingshot_crosshair(size):
    surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 0))  # Saydam arka plan
    
    # Sapan kolları
    handle_color = BROWN
    rubber_color = RED
    
    # Sapan kolu (Y şeklinde)
    handle_width = size * 0.2
    handle_height = size * 1.5
    
    # Ana kol
    pygame.draw.rect(surface, handle_color, 
                   (size - handle_width/2, size, handle_width, handle_height))
    
    # Lastik kısmı
    pygame.draw.line(surface, rubber_color, (size - handle_width*2, size - handle_width), 
                   (size, size), width=3)
    pygame.draw.line(surface, rubber_color, (size + handle_width*2, size - handle_width), 
                   (size, size), width=3)
    
    # Çatal kısım
    pygame.draw.line(surface, handle_color, (size - handle_width*2, size - handle_width), 
                   (size - handle_width/2, size), width=int(handle_width))
    pygame.draw.line(surface, handle_color, (size + handle_width*2, size - handle_width), 
                   (size + handle_width/2, size), width=int(handle_width))
    
    # Merkezde ufak bir taş
    pygame.draw.circle(surface, (100, 100, 100), (size, size - handle_width/2), handle_width/2)
    
    return surface

# Uçan kuş oluşturma
def create_bird_target(size):
    pixel_size = max(2, size // 16)  # 16x16 piksel sanat için
    adjusted_size = pixel_size * 16
    surface = pygame.Surface((adjusted_size, adjusted_size), pygame.SRCALPHA)
    surface.fill((0, 0, 0, 0))
    
    # Kuş renk paleti
    bird_color = random.choice([
        (218, 165, 32),  # Altın
        (70, 130, 180),  # Çelik Mavi
        (255, 0, 0),     # Kırmızı
        (0, 128, 0),     # Yeşil
        (255, 165, 0)    # Turuncu
    ])
    eye_color = WHITE
    beak_color = (255, 165, 0)  # Turuncu gaga
    
    # 16x16 piksel sanat (0=saydam, 1=kuş rengi, 2=göz, 3=gaga)
    bird_pixels = [
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0],
        [0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0],
        [0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0],
        [0,0,0,1,1,1,2,1,1,1,1,1,3,0,0,0],
        [0,0,1,1,1,1,1,1,1,1,1,3,3,0,0,0],
        [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
        [0,0,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
        [0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0],
        [0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0],
        [0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    ]
    
    # Kuşu piksel piksel çiz
    for y in range(len(bird_pixels)):
        for x in range(len(bird_pixels[y])):
            pixel_value = bird_pixels[y][x]
            if pixel_value != 0:
                if pixel_value == 1:
                    color = bird_color
                elif pixel_value == 2:
                    color = eye_color
                elif pixel_value == 3:
                    color = beak_color
                
                pygame.draw.rect(surface, color, 
                               (x * pixel_size, y * pixel_size, pixel_size, pixel_size))
    
    # Piksel kenarları
    if pixel_size > 3:
        for y in range(len(bird_pixels)):
            for x in range(len(bird_pixels[y])):
                if bird_pixels[y][x] != 0:
                    pygame.draw.rect(surface, BLACK, 
                                   (x * pixel_size, y * pixel_size, pixel_size, pixel_size), 1)
    
    return surface

# Görselleri oluştur
crosshair_image = create_slingshot_crosshair(SLINGSHOT_SIZE)

# Kuş sınıfı
class Bird:
    def __init__(self):
        self.size = 48
        self.x = random.randint(50, WIDTH - 50 - self.size)
        self.y = random.randint(50, HEIGHT - 150 - self.size)
        self.spawn_time = pygame.time.get_ticks()
        self.visible_duration = random.randint(1500, 2500)
        
        self.image = create_bird_target(self.size)
        
        self.speed_x = random.choice([-1, 1]) * random.uniform(1.0, 3.0)
        self.speed_y = random.choice([-1, 1]) * random.uniform(0.3, 1.5)
        
        # Kanat çırpma animasyonu için
        self.wing_state = 0
        self.wing_time = 0

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        
        # Ekran sınırlarında yön değiştir
        if self.x <= 0 or self.x >= WIDTH - self.size:
            self.speed_x *= -1
        if self.y <= 0 or self.y >= HEIGHT - self.size:
            self.speed_y *= -1
            
        # Kuşların düzensiz hareket etmesi
        if random.random() < 0.02:
            self.speed_x += random.uniform(-0.5, 0.5)
            self.speed_y += random.uniform(-0.3, 0.3)
            
            # Hız sınırlaması
            self.speed_x = max(-3, min(3, self.speed_x))
            self.speed_y = max(-2, min(2, self.speed_y))

    def draw(self, surface):
        # Kuşun yönünü hızına göre ayarla
        if self.speed_x < 0:
            flipped_image = pygame.transform.flip(self.image, True, False)
            surface.blit(flipped_image, (self.x, self.y))
        else:
            surface.blit(self.image, (self.x, self.y))

    def is_clicked(self, pos):
        # Kuşu vurmak için mesafe kontrol
        center_x = self.x + self.size // 2
        center_y = self.y + self.size // 2
        distance = ((pos[0] - center_x) ** 2 + (pos[1] - center_y) ** 2) ** 0.5
        return distance <= self.size // 2

    def is_expired(self):
        return pygame.time.get_ticks() - self.spawn_time > self.visible_duration

# Ses efektleri
def load_sound(name):
    sound = None
    try:
        # Ses dosyalarını "sounds" klasöründen yüklemeyi dene
        sound = pygame.mixer.Sound(os.path.join("sounds", name))
    except pygame.error:
        # Eğer dosya bulunamazsa, programın yanına ses klasörü oluşturma bilgisi ver
        print(f"Ses dosyası bulunamadı: {name}. Lütfen 'sounds' klasörü oluşturun ve ses dosyalarını ekleyin.")
    return sound

# Ses dosyalarını yükle
slingshot_sound = load_sound("slingshot.mp3")

# Arkaplan müziği yükleme
background_music = None
try:
    pygame.mixer.music.load(os.path.join("sounds", "backgroundmusic.mp3"))
    background_music = True
except pygame.error:
    print("Arkaplan müziği bulunamadı: backgroundmusic.mp3. Lütfen 'sounds' klasörüne ekleyin.")
    background_music = False

# Ses dosyaları yoksa, varsayılan boş ses oluştur
if not slingshot_sound:
    slingshot_sound = pygame.mixer.Sound(buffer=bytearray(b'\x00' * 44))  # Boş ses
    slingshot_sound.set_volume(0.0)  # Sesi kapat

# Başlangıç değerleri
birds = []
score = 0
spawn_delay = 1000
last_spawn_time = pygame.time.get_ticks()
max_birds = 5  # Aynı anda maksimum kuş sayısı

# Fare imlecini gizle
pygame.mouse.set_visible(False)

# Oyun döngüsü
async def main():
    global score, birds, last_spawn_time, spawn_delay, max_birds
    
    # Ses kontrolleri için açıklama yazdır
    print("Ses Kontrolleri:")
    print("- Ses dosyaları için 'sounds' klasörü oluşturun")
    print("- 'slingshot.mp3' ve 'backgroundmusic.mp3' dosyalarını ekleyin")
    print("- Ses dosyaları bulunamazsa oyun sessiz çalışır")
    
    # Arkaplan müziğini başlat
    if background_music:
        pygame.mixer.music.set_volume(0.4)  # Ses seviyesini ayarla
        pygame.mixer.music.play(-1)  # -1 parametresi sürekli tekrarlar
    
    # Bulut resimleri oluştur
    cloud_images = []
    for _ in range(3):
        cloud_size = random.randint(60, 120)
        cloud_surf = pygame.Surface((cloud_size, cloud_size//2), pygame.SRCALPHA)
        for i in range(3):
            cloud_radius = cloud_size//4
            pos_x = cloud_size//4 + i * cloud_size//4
            pos_y = cloud_size//4
            pygame.draw.circle(cloud_surf, WHITE, (pos_x, pos_y), cloud_radius)
        cloud_images.append(cloud_surf)
    
    # Bulutların pozisyonları
    clouds = []
    for _ in range(5):
        clouds.append({
            'x': random.randint(0, WIDTH),
            'y': random.randint(20, HEIGHT//3),
            'speed': random.uniform(0.2, 0.8),
            'image': random.choice(cloud_images)
        })
    
    while True:
        clock.tick(FPS)
        
        # Ekranı temizle
        screen.fill(background_color)
        
        # Bulutları çiz
        for cloud in clouds:
            screen.blit(cloud['image'], (cloud['x'], cloud['y']))
            cloud['x'] -= cloud['speed']
            if cloud['x'] + cloud['image'].get_width() < 0:
                cloud['x'] = WIDTH
                cloud['y'] = random.randint(20, HEIGHT//3)
        
        mouse_pos = pygame.mouse.get_pos()

        # Olaylar
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Sapan atış sesi çal
                if slingshot_sound:
                    slingshot_sound.play()
                
                shot_taken = False
                for bird in birds[:]:
                    if bird.is_clicked(mouse_pos):
                        birds.remove(bird)
                        score += 1
                        shot_taken = True
                        break
                
                if not shot_taken and birds:
                    # Iskaladıysa puan düşür
                    score = max(0, score - 1)

        # Yeni kuş ekle
        current_time = pygame.time.get_ticks()
        if current_time - last_spawn_time > spawn_delay and len(birds) < max_birds:
            birds.append(Bird())
            last_spawn_time = current_time
            # Zorluk seviyesini arttır
            spawn_delay = max(400, 1000 - (score // 10) * 50)
            # Maksimum kuş sayısını arttır
            max_birds = min(10, 5 + score // 15)

        # Kuşları güncelle ve çiz
        for bird in birds[:]:
            bird.update()
            if bird.is_expired():
                birds.remove(bird)
            else:
                bird.draw(screen)

        # Sapan nişangahını çiz
        screen.blit(crosshair_image, (mouse_pos[0] - SLINGSHOT_SIZE, mouse_pos[1] - SLINGSHOT_SIZE))

        # Skor ve kuş sayısı
        score_text = font.render(f"Skor: {score}", True, WHITE)
        score_rect = score_text.get_rect(topleft=(10, 10))
        pygame.draw.rect(screen, (0, 0, 0, 150), score_rect.inflate(20, 10))
        screen.blit(score_text, (10, 10))
        
        bird_text = font.render(f"Kuşlar: {len(birds)}", True, WHITE)
        bird_rect = bird_text.get_rect(topleft=(10, 50))
        pygame.draw.rect(screen, (0, 0, 0, 150), bird_rect.inflate(20, 10))
        screen.blit(bird_text, (10, 50))

        pygame.display.flip()
        
        await asyncio.sleep(0)

# Pyodide uyumluluğu
if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())