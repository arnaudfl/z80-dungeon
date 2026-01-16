import pyxel

# On initialise Pyxel en mode invisible
pyxel.init(160, 120)

try:
    # 1. On charge le pack 0x72 dans la banque 0
    pyxel.images[0].load(0, 0, "assets/0x72_DungeonTilesetII_v1.7/0x72_DungeonTilesetII_v1.7.png")
    
    # 2. On charge tes textures de murs Androx dans la banque 1
    # Le chargement via code force Pyxel à convertir les couleurs proprement
    pyxel.images[1].load(0, 0, "assets/Textures16x16ByAndrox/ALL_content.png")
    
    # 3. On sauvegarde tout dans le fichier de ressources définitif
    pyxel.save("assets/game_assets.pyxres")
    print("Succès ! Fichier 'assets/game_assets.pyxres' créé.")
    
except Exception as e:
    print(f"Erreur : {e}")