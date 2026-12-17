Title:Fact-checking Spotify Wrapped 2026: the case of John Prine
Date:12-10-26
Slug:wrapped-26
AI:true
Tags: music, data

Like many people across the world this week, I was pleased to browse through my 2026 Spotify Wrapped list. However, this year it was met with more surprise than in past years. I assumed there was an error. My third most frequent artist was a surprise. It must have been an error. Does Spotify count skips? No, a track is only counted after 30 seconds of listening. 

Apparently, I listened to a lot of John Prine. While I'm a great appreciator of John Prine's music - see his [wonderful interviews with Terry Gross](https://freshairarchive.org/guests/john-prine) where among other beautiful insights he describes starting to write songs while working as a mailman in Chicago and writing multiple classics during the first writing workshop he participated in - Spotify decided sometime around late 2024 that I need to listen to him many times a day, every day. I've had to skip his songs and add rules to [my playlist harvesters](./spotify-playlists.html) to try to exclude him. I can't bring myself to check the "exclude from my taste profile" button. So Spotify continues to feed me his songs like I'm an underweight toddler in a high chair. I'll find him in mixes, in smart shuffles, in other artists' radio...

Then I remembered that I have a way to confirm or deny this finding. Was John Prine really my third most frequently listened to artist in '26? 

Due to a fun data side quest I went on around this spring, I have a Google BigQuery table of all the tracks I've listened to on Spotify since May 2026. Each morning a Google Cloud Run Job queries the Spotify API to find what I listened to recently and stuffs it into this table. Then I remembered that I had [last.fm](https://last.fm) in the aughts. I hadn't logged in in about 10 years. So I did. I found that I had listening history from 2007, some from 2008, and steady use from 2009-11. Remember the iTunes extension that would "scrobble" your listened tracks on your laptop to last.fm? Anyway, I loaded anything into GBQ that last.fm knew I listened to. Now I had music listening history across 19 years! Admittedly spotty (pun I guess) for many of those years. But data nonetheless. This is starting to sound like a partially baked version of [MyLifeBits](https://en.wikipedia.org/wiki/MyLifeBits), which I became aware of through this excellent [2007 piece in the New Yorker](https://www.newyorker.com/magazine/2007/05/28/remember-this) (I wish I had a GBQ table of New Yorker articles I partially read and fully read from the last 19 years) that chronicles the late [Gordon Bell's](https://en.wikipedia.org/wiki/Gordon_Bell) life-logging efforts.

So my AI agent was able to answer my question with a little SQL, did I really listen to that much John Prine in '26? Yes. Just as Spotify said. I shouldn't have doubted it. I've succumbed to their listening algorithm. 

But this also nudged me to do something more than a super polished, witty, expertly animated, ho hum (yawn) online interactive Wrapped display, a table showing artists that were in my heavy rotation in 2009-2011 and 2024-26. Those in bold span the fifteen year time span. Those with asterisks, I didn't pick. Spotify did. And the algorithm is hard to stop. 

## Comparing listening across fifteen years

| Rank | 2009–2011 | Days Listened | 2024–2026 | Days Listened |
|---:|---|---:|---|---:|
| 1 | [Steve Earle](https://en.wikipedia.org/wiki/Steve_Earle) | 73 | [Dean Johnson](https://www.deanjohnsongs.com/) | 279 |
| 2 | [Townes Van Zandt](https://en.wikipedia.org/wiki/Townes_Van_Zandt) | 65 | [James McMurtry](https://en.wikipedia.org/wiki/James_McMurtry) | 155 |
| 3 | [The Band](https://en.wikipedia.org/wiki/The_Band) | 59 | [Willie Nelson](https://en.wikipedia.org/wiki/Willie_Nelson) | 155 |
| 4 | [Guy Clark](https://en.wikipedia.org/wiki/Guy_Clark) | 57 | **[Justin Townes Earle](https://en.wikipedia.org/wiki/Justin_Townes_Earle)** | 152 |
| 5 | **[John Prine](https://en.wikipedia.org/wiki/John_Prine)** | 55 | **[Neil Young](https://en.wikipedia.org/wiki/Neil_Young)** | 151 |
| 6 | [Gillian Welch](https://en.wikipedia.org/wiki/Gillian_Welch) | 52 | **[John Prine](https://en.wikipedia.org/wiki/John_Prine)** * | 139 |
| 7 | **[Justin Townes Earle](https://en.wikipedia.org/wiki/Justin_Townes_Earle)** | 50 | [Bob Dylan](https://en.wikipedia.org/wiki/Bob_Dylan) | 119 |
| 8 | [The Jayhawks](https://en.wikipedia.org/wiki/The_Jayhawks) | 48 | [Grateful Dead](https://en.wikipedia.org/wiki/Grateful_Dead) | 110 |
| 9 | [Jackson C. Frank](https://en.wikipedia.org/wiki/Jackson_C._Frank) | 47 | [Jason Isbell](https://en.wikipedia.org/wiki/Jason_Isbell) | 108 |
| 10 | [Uncle Tupelo](https://en.wikipedia.org/wiki/Uncle_Tupelo) | 46 | **[Lucinda Williams](https://en.wikipedia.org/wiki/Lucinda_Williams)** * | 108 |
| 11 | [Son Volt](https://en.wikipedia.org/wiki/Son_Volt) | 44 | [Charley Crockett](https://en.wikipedia.org/wiki/Charley_Crockett) * | 103 |
| 12 | **[Neil Young](https://en.wikipedia.org/wiki/Neil_Young)** | 43 | [Drive-By Truckers](https://en.wikipedia.org/wiki/Drive-By_Truckers) | 102 |
| 13 | [Ray LaMontagne](https://en.wikipedia.org/wiki/Ray_LaMontagne) | 43 | [Kathleen Edwards](https://en.wikipedia.org/wiki/Kathleen_Edwards) | 100 |
| 14 | [Gram Parsons](https://en.wikipedia.org/wiki/Gram_Parsons) | 43 | [Neko Case](https://en.wikipedia.org/wiki/Neko_Case) | 99 |
| 15 | **[Lucinda Williams](https://en.wikipedia.org/wiki/Lucinda_Williams)** | 43 | [Kacy & Clayton](https://en.wikipedia.org/wiki/Kacy_%26_Clayton) | 98 |

Things to note:

 * last.fm - at least when I was an active user - has a radio model where you seed it with something you like and it just plays. You don't get to choose. Spotify allows you to play anything you want. 
 * I listen to Spotify quite a bit more than I did last.fm in ~2010. I attribute this to smartphones. It's always available so I listen not just at my desk but while walking, driving, etc.
 * It looks like Lucinda Williams and Charley Crockett are also artists the Spotify algorithms think I need a lot of. Lucinda is tried and true but I don't recall choosing her music as a starting point very often. 
 * Dean Johnson is the one artist in my list without a Wikipedia page as of this writing. That's too bad. He should be famous.  

## AI disclosure

I've attempted to write this post the way one may have back in 2024, by typing the words into a text editor (remember those?) to form sentences. I did not rely on AI to draft the content.

Ways I used AI to draft this post:

* query my GBQ table for listening history
* discover that I hadn't captured as much listening history as I thought. Although two groups of three solid years 15 years apart isn't so bad
* find Wikipedia URLs for artists
* find a better way to summarize my listening history
* copy editing