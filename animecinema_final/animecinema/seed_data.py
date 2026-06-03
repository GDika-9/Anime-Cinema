"""
Run this once after migrating to populate the database with all 9 anime.

    python seed_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moviesite.settings')
django.setup()

from movies.models import Anime

anime_data = [
    {
        'title': 'Attack on Titan',
        'slug': 'attack-on-titan',
        'genre': 'Dark Fantasy',
        'episodes': 100,
        'year': 2013,
        'rating': 7.2,
        'card_image': '1aot.webp',
        'poster_image': 'aot poster.webp',
        'description': 'In a world where humanity shelters behind towering walls from man-eating Titans, a determined teen joins the elite Survey Corps to fight the giants and uncover the secrets of their origin.',
        'gallery_urls': 'https://i.pinimg.com/736x/fd/31/96/fd3196b35eb0cc832b96d1623b893d20.jpg,https://static.wikia.nocookie.net/shingekinokyojin/images/4/4f/Mikasa_Ackermann_%28Anime%29_character_image.png/revision/latest?cb=20231105175401,https://w0.peakpx.com/wallpaper/250/546/HD-wallpaper-armin-aot-armin-arlert-attack-on-titan-eren-levi-levi-ackerman-mikasa-shingeki-no-kyojin-titan.jpg,https://i.redd.it/03ch231bhabd1.jpeg,https://static.wikia.nocookie.net/shingekinokyojin/images/e/e4/Hange_Zo%C3%AB_%28Anime%29_character_image.png/revision/latest?cb=20210221212604,https://media4.giphy.com/media/l0Iyoy5VglR6QKJiw/giphy.gif',
        'cast_urls': 'https://onlyhit.us/cdn/uploads/prtimes/2026/01/695c7f5d361ff.jpg,https://i.idol.st/u/voiceactress/2LzRwoIshikawa-Yui-90bn2Q.jpg,https://media.pocketmonsters.net/staff/4873/main.png,https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS64a7hKEWBhQZWFiNNwyIgPFQqxYm0IPbVxw&s,https://m.media-amazon.com/images/M/MV5BNWU1MGQxMTctOTRhOC00NzY5LTgyM2UtNmNmOGQ3NzcyZjJlXkEyXkFqcGc@._V1_FMjpg_UX1000_.jpg',
    },
    {
        'title': 'Death Note',
        'slug': 'deathnote',
        'genre': 'Psychological Thriller',
        'episodes': 37,
        'year': 2006,
        'rating': 7.0,
        'card_image': 'deathnote poster.webp',
        'poster_image': 'deathnote poster.webp',
        'description': 'An intelligent high school student goes on a secret crusade to eliminate criminals from the world after discovering a notebook capable of killing anyone whose name is written into it.',
        'gallery_urls': 'https://wallpapers-clan.com/wp-content/uploads/2022/12/death-note-light-yagami-pfp-3.jpg,https://i.pinimg.com/originals/71/23/1b/71231b529fc83c1081555a4badefa460.jpg,https://i.pinimg.com/originals/48/dd/94/48dd94acffa1404c90a0b2882354cad7.jpg,https://wallpapers.com/images/thumbnail/death-note-rem-1080-x-1080-wallpaper-600ayrmpi2a6lre8.webp, https://alchetron.com/cdn/near-death-note-17a36f27-328f-4b9b-be59-fe007f96225-resize-750.png,https://media4.giphy.com/media/3pTtbLJ7Jd0YM/giphy.gif',
        'cast_urls': 'https://bodysize.org/wp-content/uploads/2021/12/Mamoru-Miyano-300x400.jpg,https://m.media-amazon.com/images/M/MV5BMzUyYzVhNTYtMjY1NS00NmIxLWI5N2EtZWU4NDNiNTc0NjcwXkEyXkFqcGc@.jpg,https://static.wikia.nocookie.net/finalfantasy/images/f/f8/Aya_Hirano.jpg/revision/latest/scale-to-width-down/180?cb=20151007042247,https://magnority.com/storage/person/01/KrhgUJXNUd.webp,https://asianwiki.com/images/9/98/Shido_Nakamura-p01.jpg',
    },
    {
        'title': 'Haikyuu',
        'slug': 'haikyuu',
        'genre': 'Sports',
        'episodes': 85,
        'year': 2014,
        'rating': 8.4,
        'card_image': '1haikyuu.webp',
        'poster_image': 'haikyuu poster.webp',  # same image used for detail poster
        'description': "Determined to be like the volleyball championship's star player nicknamed 'the small giant', Shoyo joins his school's volleyball club.",
        'gallery_urls': 'https://i.pinimg.com/736x/40/56/d4/4056d4528471c79cdac578597d813a71.jpg,https://i.pinimg.com/736x/ca/bd/16/cabd16d384ebdefbcafe369871a7bf7d.jpg,https://i.redd.it/who-do-you-think-is-the-better-setter-atsumu-or-oikawa-v0-bkeumlohrsa91.jpg?width=610&format=pjpg&auto=webp&s=0ed82eb97e9ead0c898ed0417f25786caf0cbfff,https://i.redd.it/sicmbw44nocb1.jpg,https://static.wikia.nocookie.net/petstarplanet-ultimate-fanon/images/f/f0/Kenma_Kozume.png/revision/latest?cb=20210219075313,https://media1.giphy.com/media/EPXlKaQdALEKk/giphy.gif',
        'cast_urls': 'https://www.handthatfeedshq.com/wp-content/uploads/2019/01/kaito-ishikawa-2018-profile-e1548420839642-1.jpg,https://www.animenewsnetwork.com/images/encyc/P113308-1508752882.1543475234.jpg,https://www.animenewsnetwork.com/images/encyc/P1289-1853033312.1741066863.jpg,https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSeIq57WpOEv1HQGgnSNav0dWvuky7zMigNPw&s,https://onlyhit.us/cdn/uploads/prtimes/2026/01/695c7f5d361ff.jpg',
    },
    {
        'title': 'Jujutsu Kaisen',
        'slug': 'jujutsu-kaisen',
        'genre': 'Dark Fantasy',
        'episodes': 47,
        'year': 2020,
        'rating': 8.0,
        # No local image — using Solo Leveling card as placeholder; replace if you have it
        'card_image': 'jjk poster.webp',
        'poster_image': 'jjk poster.webp',
        'description': "A boy swallows a cursed talisman — the finger of a demon — and becomes cursed himself. He enters a shaman's school to locate the demon's other body parts and exorcise himself.",
        'gallery_urls': 'https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjr7dMF3gSssIaniedWFZhdzrs64-zi9cULwMo7DNbOJU99VlMDkxF_Y0OJSCzn7C_Yto5E3Sjs9dk93JmNhb80qNlzcYlpFL8EF0ufwyXJ7LvVK5opeNon3urVV5AL8zi-pko-ms4UB7Mx3yjPYxgVT2BkaR-B9g61pjk4ggS1SVu8WIetX9qfJa6KE1la/s16000-rw/choso-jjk-pfp-21.jpg,https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgvvu6pxxXM4zr-ZxxDLfWOci6lUMxeziW2gY1QukQTpXSp1NdhC9K22PWs3UUvKE3-FAjN8Gi75bUtdy7lsD0XY84nqT7hONRbUF46avaSD0IMs7MppV5BE_rz7AmkHdDuJzxfUwKtgvtH4jOP1RG2pi5-T30bOxsbM1T3zWA8lTvyP38_2xy0Qs6ercjM/s16000-rw/sukuna-pfp-19.jpg,https://i.pinimg.com/originals/9d/17/39/9d17398f72e1602dd7305ab61fbbeb34.jpg,https://avatarfiles.alphacoders.com/364/thumb-350-364787.webp,https://i.pinimg.com/originals/48/42/a9/4842a98198ee21d7ed263820b0bfbffa.jpg,https://media0.giphy.com/media/4VLpDthS2AV8oADcHc/giphy.gif',
        'cast_urls': 'https://static.wikia.nocookie.net/ultra/images/6/60/Junya_Enoki.png/revision/latest/scale-to-width-down/268?cb=20220623021541,https://m.media-amazon.com/images/M/MV5BYmIzYjYxMWUtMzZhYy00MjQwLTg0MWQtNzUxZWI2ZTE4MDg4XkEyXkFqcGc@.jpg,https://asianwiki.com/images/1/1c/Kenjiro_Tsuda-p1.jpg,https://static.wikia.nocookie.net/banana-fish/images/a/a9/Yuma_Uchida.jpg/revision/latest?cb=20190213050049,https://www.detectiveconanworld.com/wiki/images/thumb/1/12/Takahiro_Sakurai.jpeg/275px-Takahiro_Sakurai.jpeg',
    },
    {
        'title': 'Naruto',
        'slug': 'naruto',
        'genre': 'Action',
        'episodes': 220,
        'year': 2002,
        'rating': 6.8,
        'card_image': 'naruto poster.webp',
        'poster_image': 'naruto poster.webp',
        'description': "Naruto Uzumaki, a mischievous adolescent ninja, struggles as he searches for recognition and dreams of becoming the Hokage, the village's leader and strongest ninja.",
        'gallery_urls': 'https://i.pinimg.com/736x/bd/0b/e5/bd0be5136e4214a25a160af157e92d43.jpg,https://static.wikia.nocookie.net/tatsufannon/images/7/7f/Gaara.png/revision/latest/scale-to-width-down/280?cb=20120624023859&path-prefix=es,https://i.pinimg.com/originals/5d/e2/da/5de2dae9d5ac9eb3f3979230a9d13a25.jpg,https://i.redd.it/fb1opxtsn33d1.jpeg,https://i.pinimg.com/originals/95/c4/e1/95c4e1df82b24d22f1940692f9849265.jpg,https://media1.giphy.com/media/OU6tgBi0YJ4HK/giphy.gif',
        'cast_urls': 'https://static.wikia.nocookie.net/pokemon/images/6/61/Junko_Takeuchi.jpg/revision/latest/scale-to-width-down/268?cb=20230521051408,https://images.plex.tv/photo?size=large-1920&scale=1&url=https://metadata-static.plex.tv/people/5d7768407228e5001f1e0356.jpg,https://anibase.net/files/67f0a3d8b72c3ee936de6bb754edac88/320,https://images.plex.tv/photo?size=large-1920&scale=1&url=https://metadata-static.plex.tv/9/people/9e5ac1ef44845712ef110e7a670fe6b4.jpg,https://static.wikia.nocookie.net/ensemble-stars/images/c/c2/Showtaro_Morikubo_Profile.png/revision/latest/scale-to-width-down/268?cb=20250709213100',
    },
    {
        'title': 'One Piece',
        'slug': 'one-piece',
        'genre': 'Shonen Adventure',
        'episodes': 1200,
        'year': 1999,
        'rating': 6.5,
        'card_image': 'one piece poster.webp',
        'poster_image': 'one piece poster.webp',
        'description': 'Monkey D. Luffy, a pirate with rubber powers, forms the Straw Hat crew and sails the Grand Line, battling rivals and the World Government on a quest for the legendary treasure One Piece and the title of Pirate King.',
        'gallery_urls': 'https://i.pinimg.com/originals/21/75/2a/21752a8326311870ac22f1b27a0f93db.jpg,https://i.pinimg.com/originals/b2/9a/94/b29a94256ec573a5cb7d02e136a008eb.jpg,https://i.pinimg.com/originals/83/fb/be/83fbbe0378accf45db24cc531e6ed4d7.jpg,https://preview.redd.it/nico-robin-is-the-most-beautiful-girl-in-one-piece-prove-me-v0-wgr2fxyoxf0f1.jpeg?width=1920&format=pjpg&auto=webp&s=7ba1579ebb2fff4eec19519324344793862dfb14,https://wallpapercave.com/wp/wp12928031.jpg,https://media3.giphy.com/media/TXSxuSHx9i6TNeBSry/giphy.gif',
        'cast_urls': 'https://m.media-amazon.com/images/M/MV5BNzRmZjIzMGMtMTdmNi00Njg5LTk0NjEtYTI3ZTZmMTczNmFjXkEyXkFqcGc@.jpg,https://m.media-amazon.com/images/M/MV5BMTY1MjU1Y2UtNWNkZi00MzAwLTk0ZmUtMjRmYjAxYmI5MjBlXkEyXkFqcGc@.jpg,https://static.wikia.nocookie.net/powerrangers/images/8/8f/Kazuya_Nakai.jpg/revision/latest/scale-to-width-down/268?cb=20231114082400,https://magnority.com/storage/person/01/KrhgUJXNUd.webp,https://m.media-amazon.com/images/M/MV5BYzMwNWVlNGUtYWZhMS00NjA2LWExOTAtZTExYTY1MzcyMTA1XkEyXkFqcGc@.jpg',
    },
    {
        'title': 'Sailor Moon',
        'slug': 'sailor-moon',
        'genre': 'Magical Superhero',
        'episodes': 200,
        'year': 1992,
        'rating': 6.5,
        'card_image': '1samoon.webp',
        'poster_image': 'sailor moon.webp',
        'description': 'The magical action-adventures of a teenage girl who learns of her destiny as the legendary warrior Sailor Moon and must band together with the other Sailor Scouts to defend the Earth and Galaxy.',
        'gallery_urls': 'https://i.pinimg.com/originals/6d/81/71/6d8171a014d12eea134194119ebd33cf.jpg,https://static.wikia.nocookie.net/disneythehunchbackofnotredame/images/b/bf/Mamoru.jpg/revision/latest?cb=20200407000908,https://64.media.tumblr.com/707c81cae4069754385b8be4feddb169/ee48a534fcf24ef9-93/s1280x1920/fe6c5c1280364e075502cfb4cf18e6ee3561cf94.jpg,https://www.animefeminist.com/wp-content/uploads/2018/08/sailorsaturn.jpg,https://i.redd.it/wpgqtmj8p8z41.png,https://media1.giphy.com/media/14t91QH2dEv9sI/giphy.gif',
        'cast_urls': 'https://preview.redd.it/kotono-mitsuishi-is-retiring-from-the-role-of-usagi-tsukino-v0-3hd520kd2zjb1.jpg?width=640&crop=smart&auto=webp&s=83bc78570affe2d42a72f35b2ac963c9e717edce,https://www.nishimura.com/sites/default/files/people/img/t_furuya_tmb.jpg,https://i.fod.fujitv.co.jp/imf/synth/w=540,h=540,a=0,u=0,f=webp:auto/img/person/W93-1981.jpg,https://www.animenewsnetwork.com/images/encyc/P528-1117408522.1767647269.jpg,https://static.tvtropes.org/pmwiki/pub/images/rica_fukami.jpg',
    },
    {
        'title': 'Solo Leveling',
        'slug': 'solo-levelling',
        'genre': 'Action Fantasy',
        'episodes': 25,
        'year': 2024,
        'rating': 6.8,
        'card_image': '1slevel.webp',
        'poster_image': 'solo levelling poster.webp',
        'description': 'Follows the adventures of Sung Jinwoo in a world that is constantly threatened by monsters and evil forces. Sung transforms himself from the weakest hunter of all mankind to one of the strongest hunters in existence.',
        'gallery_urls': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSR9PFQ7lWbUsRpHLC4g5R6bqKiDPnXWfvzLA&s,https://i.pinimg.com/564x/eb/ac/88/ebac881433ca00133671a01d11949f44.jpg,https://static.wikia.nocookie.net/solo-leveling/images/2/23/Andre1.jpg/revision/latest/scale-to-width-down/250?cb=20211103151323,https://static.wikia.nocookie.net/solo-leveling/images/a/a3/Zhigang8.jpg/revision/latest?cb=20210427152441,https://static.wikia.nocookie.net/solo-leveling/images/f/fd/Chris3.jpg/revision/latest?cb=20210815033515,https://media3.giphy.com/media/tS0CcZuHPjyOgiWbgN/giphy.gif',
        'cast_urls': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSSL-htYwScxFnfyWH2CaHeVjJqrkI9KXQaXg&s,https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRVMvDe9t6GWQ3lCvXfaQhvXyeUzRri_zpCJA&s,https://www.animeclick.it/immagini/autore/Rintaro_Nishi/cover/832-Rintaro_Nishi-foto.jpg,https://m.media-amazon.com/images/M/MV5BNGUwYjIzZDgtZjQ3NC00ZGQ1LTg2MjYtY2I0MGU4NjkxOGUzXkEyXkFqcGc@._V1_.jpg,https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS3piqT3sYHCFV_iW3AIUSUMcbK8kitYcE4aQ&s',
    },
    {
        'title': 'Tokyo Ghoul',
        'slug': 'tokyo-ghoul',
        'genre': 'Dark Fantasy',
        'episodes': 50,
        'year': 2014,
        'rating': 7.2,
        'card_image': '1tokyoghoul.webp',
        'poster_image': 'tokyo ghoul poster.webp',
        'description': 'A Tokyo college student is attacked by a ghoul, a superpowered human who feeds on human flesh. He survives, but has become part ghoul and becomes a fugitive on the run.',
        'gallery_urls': 'https://cdn.wallpapersafari.com/14/83/Va6jSs.jpg,https://animehunch.com/wp-content/uploads/2020/09/Rize-Kamishiro-Tokyo-Ghoul-e1600779777348.jpg,https://cdn.rafled.com/anime-icons/images/86bfb7e713fe6d589a17796680858474beae88e84475d7cd0fdd7b023ea2d00e.jpg,https://i.pinimg.com/originals/c6/25/04/c625040e989b5f76fec0e4d7a3d9a9d1.jpg,https://images.saymedia-content.com/.image/c_limit,cs_srgb,fl_progressive,q_auto:eco,w_700/MTgzOTM4OTAzMDM5MDkyNjIx/eto-yoshimuras-complexity-the-one-eyed-owl-tokyo-ghoul-characters-explained.jpg,https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExNTFyNGFmNzU5anZ2MDM1ZHJrZ3l5bTh0NHpkdTZ0d3UyMWE5d252ciZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/mKAc6ZZqeE4Ao/giphy.gif',
        'cast_urls': 'https://static.wikia.nocookie.net/ensemble-stars/images/b/b8/Natsuki_Hanae_Profile.png/revision/latest/scale-to-width-down/268?cb=20250709213049,https://m.media-amazon.com/images/M/MV5BNjRmMWJmMTAtNDRmOS00Y2Y1LWIwM2EtYTgxNGYxM2ZjZDBlXkEyXkFqcGc@.jpg,https://static.jojowiki.com/images/thumb/1/1d/latest/20240107120942/Mamoru_Miyano_Infobox.png/400px-Mamoru_Miyano_Infobox.png,https://m.media-amazon.com/images/M/MV5BNTUyYmI3YjYtN2QxMy00NzMzLThkY2EtMDY1NWRkNzZkMTA5XkEyXkFqcGc@.jpg,https://m.media-amazon.com/images/M/MV5BNjNhZDA4OTMtOGVlYi00MDA5LWI5N2EtYzhhODU1OTRhNWE0XkEyXkFqcGc@.jpg',
    },
]

print("Seeding anime data...")
for data in anime_data:
    anime, created = Anime.objects.get_or_create(
        slug=data['slug'],
        defaults={k: v for k, v in data.items() if k != 'slug'}
    )
    print(f"  {'Created' if created else 'Already exists'}: {anime.title}")

print("\nDone! All 9 anime are in the database.")
print("Note: Death Note and Jujutsu Kaisen use placeholder card images.")
print("Add their images to movies/static/movies/images/ and update via admin if needed.")
