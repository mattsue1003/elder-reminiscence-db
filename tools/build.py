import json,os
V=json.load(open(os.path.join(os.path.dirname(__file__),'videos.json')))
B="https://mattsue1003.github.io/"
CATS=[
 dict(k="game",n="懷舊團康",s="一群人一起玩",why="團體一起動、一起笑，最容易帶出「以前我們也這樣玩」的話題。",how=["先看影片學玩法，自己試一次。","把道具換成長輩熟悉的東西：扇子、沙包、手帕。","玩完問一句「以前也玩過類似的嗎？」"],
      sites=[("撲克牌破冰 7 種玩法","poker-icebreakers","看動畫就會玩"),("音樂律動影片資料庫","oldsongdance","378 支老歌律動"),("日本日照團康影片庫","japan-dayservice-activity-videos","日照團康中文整理"),("長者遊戲簡報生成器","order-different-slides","8 種玩法直接投影")]),
 dict(k="toy",n="懷舊童玩",s="小時候的玩具",why="童玩是手的記憶。東西一拿到手上，很多長輩不用想就會玩，還會反過來教你。",how=["先放影片，問「這個你玩過嗎？」","把實物交到長輩手上，請他示範。","問「跟誰玩？在哪裡玩？輸了怎麼辦？」"],
      sites=[("長者懷舊童玩資料庫","old-toys-game-rules","童玩玩法與規則"),("沙包與簡易道具玩法","poker-dice-game","簡易道具教案庫")]),
 dict(k="video",n="懷舊影片",s="老街景、老節目",why="會動的畫面比照片更容易認出來。老街、火車、布袋戲、歌仔戲，一看就知道是自己的年代。",how=["先算長輩 10 到 30 歲是民國幾年，挑那個年代的影片。","只播一兩分鐘就暫停，問「這是哪裡？」","跟著他有反應的畫面往下聊，不用看完。"],
      sites=[("懷舊教材百寶箱","reminiscence-toolbox","影片、照片、音樂來源"),("消失的景點猜猜看","taiwan-lost-places","15 個已消失的景點"),("臺灣歷史時光機","taiwan-different","老場景大家來找碴")]),
 dict(k="ad",n="懷舊廣告",s="一句廣告詞就接得上",why="廣告短、重複播了好多年，廣告歌和廣告詞常常脫口而出，很適合注意力短的長輩。",how=["播一支，唱到一半暫停，請長輩接下一句。","問「這個東西你家買過嗎？多少錢？」","有實物更好：綠油精、花露水、大同電鍋。"],
      sites=[("懷舊教材百寶箱","reminiscence-toolbox","更多廣告與影片來源")]),
 dict(k="music",n="懷舊音樂",s="前奏一下就有反應",why="音樂記憶留得最久。語言和年代要對：台語、國語、客語、日語，各有各的歌。",how=["播前奏先猜歌名，猜不到就二選一。","副歌一起唱，記不得歌詞就哼。","唱完問「以前在哪裡聽？跟誰一起唱？」"],
      sites=[("台灣金曲猜歌","pop-song-guess","依年代分 15 組 300 首"),("鄧雨賢金曲猜猜看","teng-yuhsien-songs","望春風、雨夜花"),("老歌接唱王","song-relay-dots","停下來接著唱"),("老歌星猜猜看","old-star-guess","看照片猜歌星"),("客家金曲猜歌","hakka-old-music-guess","客家長輩"),("日本演歌猜歌","japan-old-music-guess","受日本教育的長輩")]),
 dict(k="movie",n="懷舊電影",s="戲院裡的青春",why="看電影常常連著約會、朋友和戲院門口的零食。預告片只有一兩分鐘，剛好當話題開頭。",how=["播預告片，問「這部你看過嗎？」","聊戲院：哪一家、票價、跟誰去。","再播電影主題曲，一起唱。"],
      sites=[("老歌故事猜猜看","song-story-guess","電影與老歌的故事"),("懷舊教材百寶箱","reminiscence-toolbox","老電影哪裡找")]),
]
html=open(os.path.join(os.path.dirname(__file__),'tpl.html')).read()
html=html.replace('/*DATA*/','const V=%s;const CATS=%s;const B=%s;'%(json.dumps(V,ensure_ascii=False,separators=(',',':')),json.dumps(CATS,ensure_ascii=False,separators=(',',':')),json.dumps(B)))
open(os.path.join(os.path.dirname(__file__),'..','index.html'),'w').write(html)
print(len(html))
