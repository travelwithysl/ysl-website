# Journal articles. Written for YSL to review before publishing; no news items, no dated promotions.
# Each article: slug, cat (dest / tips / corp), title, lead (also the card excerpt), date, read time,
# image (img) or a placeholder (slot: c1, c2, label), body (HTML), and a closing call to action.

from planner import calendar as _planner

WA = 'Chat on WhatsApp'

ARTICLES = [
  dict(slug='holiday-planner-2027', cat='tips', seo='Malaysia Long Weekends 2027: Holiday Planner and Where to Go', title='2027 holiday planner: ten days of leave, three long breaks',
    lead='The 2027 calendar is kind to travellers. Take leave on the right ten days and you get three breaks of nine days each. Here is when to take it, and where to go.',
    excerpt='When to take leave in 2027, and the trips that fit each break.',
    date='22 December 2026', read='4 min read', img='gd-turkiye-hero.jpg', alt='Hot-air balloons over the valleys of Cappadocia at sunrise',
    body='''<h2>The year at a glance</h2>
    ''' + _planner() + '''
    <p class="lv-note">For Selangor and Kuala Lumpur, with Saturday and Sunday off. Some dates may still change.</p>
    <h2>Plan these three first</h2>
    <h3>February: snow, balloons or a beach</h3>
    <p>Take 9 to 12 February off and Chinese New Year becomes a nine-day break. <a href="tour-ap-finland.html">Finnish Lapland</a> leaves on 6 February and <a href="tour-gd-turkiye.html">Türkiye</a> on 7 February; both come home on Monday the 15th, so add one more day of leave. Short of leave? <a href="tour-gd-bali.html">Bali</a> on 6 February needs only two days.</p>
    <h3>March: nine days for three</h3>
    <p>Take 8, 9 and 12 March. <a href="tour-gd-turkiye.html">Türkiye</a> runs from 6 to 14 March and fits the Raya break exactly. <a href="tour-gd-bali.html">Bali</a> on 10 March takes just one day of leave.</p>
    <h3>May: two holidays in one week</h3>
    <p>Hari Raya Haji on Monday and Wesak Day on Thursday leave three days to fill. <a href="tour-ap-australia.html">Sydney and Melbourne</a> and <a href="tour-ap-zhangjiajie.html">Zhangjiajie</a> both run from 15 to 23 May.</p>
    <p class="pull">Three days of leave in May, nine days away.</p>
    <h2>Make the most of the short ones</h2>
    <p>Thaipusam, Merdeka and Malaysia Day are made for a trip close to home: see our guide to <a href="journal-long-weekend-malaysia.html">long weekends in Malaysia</a>. With two days of leave in June, <a href="tour-gd-vietnam.html">Da Nang</a> or <a href="tour-gd-taiwan.html">Taipei</a> fits from 3 to 7 June. In October, three days of leave buys six in <a href="tour-gd-korea.html">Korea</a>, in time for the autumn colour.</p>
    <h2>Two dates for the Silk Road</h2>
    <p>Our own <a href="tour-qinghai-gansu.html">Majestic Qinghai &amp; Gansu</a> tour leaves on 4 June and 22 October. Ten days across deserts, painted caves and salt lakes, each beside a public holiday, for about five days of leave.</p>
    <h2>End the year in the snow</h2>
    <p>Christmas and New Year’s Day both fall on a Saturday. Take 27 to 31 December and you have nine days. <a href="tour-ap-dongbei.html">Harbin and Changbai Mountain</a>, from 26 December to 2 January, fits inside.</p>
    <div class="callout">Holidays differ from state to state, and some dates may still move. Check your own state’s calendar before you apply for leave, then book early: these weeks fill first.</div>''',
    cta=('Plan your 2027 trips', 'Tell us which break you have in mind and who is travelling, and we’ll suggest the departures that fit.', 'tours.html', 'Browse tours')),

  dict(slug='chinese-new-year-2027', cat='dest', seo='Chinese New Year 2027 Holiday Packages from Malaysia: 8 Group Tours for the Long Break', title='Chinese New Year 2027: eight trips for the long break',
    lead='Chinese New Year falls on Saturday 6 February 2027. With the public holidays and a few days of leave, the break stretches to a week or more: long enough for snow, a southern summer or old Shanghai. These are the eight departures we would book first.',
    excerpt='Eight group tours that leave around 6 February 2027.',
    date='3 November 2026', updated='29 December 2026', read='6 min read', img='ap-finland-hero.jpg', pos='30% 60%', alt='A reindeer sleigh ride through a snowy forest in Finnish Lapland',
    body='''<p>Chinese New Year brings one of the longest breaks of the year. In 2027 the first day falls on Saturday 6 February. Put the public holidays together with a few days of annual leave and you have a week or more: time for snow in Lapland, summer in Sydney, or the water towns near Shanghai.</p>
    <p>Each of these group tours leaves within a few days of the new year, with return flights from Kuala Lumpur, hotels, meals and a tour leader arranged.</p>
    <h2>At a glance</h2>
    <table class="data-table"><thead><tr><th scope="col">Tour</th><th scope="col">Length</th><th scope="col">Departs</th></tr></thead><tbody><tr><td>Sydney and Melbourne</td><td>9 days</td><td>4 Feb</td></tr><tr><td>Tokyo to Osaka via Mount Fuji</td><td>7 days</td><td>4 Feb</td></tr><tr><td>Finnish Lapland</td><td>10 days</td><td>3, 6 Feb</td></tr><tr><td>Türkiye</td><td>9 days</td><td>4, 7 Feb</td></tr><tr><td>Shanghai, Suzhou and Hangzhou</td><td>8 days</td><td>10 Feb</td></tr><tr><td>Bali and Lovina</td><td>5 days</td><td>30 Jan, 6, 7 Feb</td></tr><tr><td>Da Nang, Hoi An and Hue</td><td>5 days</td><td>3, 4, 9, 10 Feb</td></tr><tr><td>Spain and Portugal</td><td>12 days</td><td>6 Feb</td></tr></tbody></table>
    <p>Departures open for booking on 29 December 2026. Ask us which still have seats.</p>
    <h2>1. Sydney and Melbourne in summer</h2>
    <p>February is high summer in Australia: long evenings on Sydney Harbour, the Blue Mountains, the Great Ocean Road and little penguins coming ashore at dusk. Nine days, and a small time difference that children sleep off easily. <a href="tour-ap-australia.html">See the Australia tour</a>.</p>
    <h2>2. Japan, from Tokyo to Osaka</h2>
    <p>Winter’s clear, dry air gives the best views of Mount Fuji, and the thatched farmhouses of Shirakawa-go look their best under snow. Seven days from Tokyo to Osaka, with Takayama and Kyoto on the way. <a href="tour-gd-japan.html">See the Japan tour</a>.</p>
    <h2>3. Finnish Lapland and the northern lights</h2>
    <p>The long Arctic nights of February are prime time for the aurora. Days are for husky and reindeer sleighs, snow and a king crab lunch across the border in Norway. A trip the children will talk about for years. <a href="tour-ap-finland.html">See the Lapland tour</a>.</p>
    <h2>4. Türkiye</h2>
    <p>Winter is Türkiye’s quiet season: shorter queues in Istanbul, and balloons over a frosted Cappadocia at dawn. Nine days through Istanbul, Pamukkale and Cappadocia, with two departures around the new year. <a href="tour-gd-turkiye.html">See the Türkiye tour</a>.</p>
    <h2>5. Shanghai and the water towns</h2>
    <p>Red lanterns over the canals of Wuzhen, West Lake in winter, the old lanes of Suzhou, and Yuyuan in its new-year best. Eight days, with one left free in Shanghai. <a href="tour-gd-shanghai.html">See the Shanghai tour</a>.</p>
    <h2>6. Bali and Lovina</h2>
    <p>The shortest trip on the list: five days, a three-hour flight, and no jet lag. Ubud, the volcano at Kintamani, a dawn boat out to the dolphins at Lovina and sunset at Tanah Lot. February is Bali’s wet season, so expect an afternoon shower; mornings are usually clear. <a href="tour-gd-bali.html">See the Bali tour</a>.</p>
    <h2>7. Da Nang, Hoi An and Hue</h2>
    <p>Vietnam celebrates Tết on the same day, so Hoi An’s lanterns are out in force. Central Vietnam is mild in February, the Golden Bridge at Ba Na Hills is cool, and the flight is under three hours. <a href="tour-gd-vietnam.html">See the Da Nang tour</a>.</p>
    <h2>8. Spain and Portugal</h2>
    <p>For families who can take two weeks: Porto, Lisbon, Seville, Toledo, Madrid and Barcelona, with mild days, orange trees in Seville and far fewer visitors than in summer. <a href="tour-ap-spain-portugal.html">See the Spain and Portugal tour</a>.</p>
    <p class="pull">One long break, eight ways to spend it.</p>
    <h2>Prefer the water?</h2>
    <p>A Yangtze River cruise through the Three Gorges leaves Kuala Lumpur on 7 February, the second day of the new year: eight days with the river doing the travelling. Ask us about it, or about other <a href="services.html#cruises">cruises</a>.</p>
    <h2>Book early</h2>
    <p>Seats around the new year go first, on flights and on group tours. Several departures have already closed, so if your dates are fixed, confirm now. Check that every passport is valid for at least six months after you arrive.</p>
    <div class="callout">Some shops, restaurants and sights in China, Taiwan and Vietnam close for the first days of the new year. Our tours are planned around these dates.</div>''',
    cta=('Plan your Chinese New Year trip', 'Tell us who is travelling and how many days you have, and we’ll hold seats on the departure that fits.', 'tours.html', 'Browse tours')),

  dict(slug='long-weekend-malaysia', cat='dest', seo='Malaysia Long Weekends 2027: Where to Go for a Short Break', title='Long weekends in 2027: where to go in Malaysia',
    lead='The first long weekends of 2027 come early, on 22 January and 1 February. Three days is plenty for a proper break, no passport needed. Here is where we would go.',
    excerpt='Hill stations, heritage towns and islands, a short drive or flight away.',
    date='3 November 2026', updated='29 December 2026', read='5 min read', img='jr-long-weekend.jpg', alt='Tea estates rolling over the hills of the Cameron Highlands', credit='Photo: Will Ellis, <a href="https://commons.wikimedia.org/w/index.php?curid=1872781" rel="noopener" target="_blank">Wikimedia Commons</a>, CC BY 2.0',
    body='''<p>Some of the best trips are the short ones. A long weekend is enough to swap the city for cool hill air, a plate of hawker food in a heritage town, or a quiet beach, and be back at your desk the next morning without jet lag.</p>
    <h2>Dates to mark</h2>
    <table class="data-table"><thead><tr><th scope="col">Holiday</th><th scope="col">2027</th><th scope="col">The break</th></tr></thead><tbody><tr><td>Thaipusam</td><td>Fri 22 Jan</td><td>3 days, in states that observe it</td></tr><tr><td>Federal Territory Day</td><td>Mon 1 Feb</td><td>3 days, in Kuala Lumpur, Putrajaya and Labuan</td></tr><tr><td>Hari Raya Haji</td><td>Mon 17 May</td><td>3 days</td></tr><tr><td>Wesak Day</td><td>Thu 20 May</td><td>4 days, with Friday off</td></tr><tr><td>Agong’s Birthday</td><td>Mon 7 Jun</td><td>3 days</td></tr><tr><td>Malaysia Day</td><td>Thu 16 Sep</td><td>4 days, with Friday off</td></tr></tbody></table>
    <p>Holidays differ from state to state, so check your own state’s calendar before you plan. For the whole year, with the best days to take leave, see our <a href="journal-holiday-planner-2027.html">2027 holiday planner</a>.</p>
    <h2>A few hours by road</h2>
    <h3>Cameron Highlands</h3>
    <p>Tea estates rolling over the hills, strawberry farms, mossy forest trails and air cool enough for a jumper. About three and a half hours from Klang. Rain is common in the afternoon, so plan the outdoor walks for the morning.</p>
    <h3>Fraser’s Hill</h3>
    <p>Quieter than the Camerons and closer, at around two hours: old stone bungalows, a little clock tower, jungle walks and some of the best birdwatching in the country. A place to do very little, very well.</p>
    <h3>Ipoh</h3>
    <p>Old-town lanes, white coffee and bean sprout chicken, murals and café-lined back streets, and limestone hills all around. About two and a half hours away, and easy to pair with a night in the Camerons.</p>
    <h3>Melaka</h3>
    <p>Two hours south: Jonker Street, the red buildings of Dutch Square, a river cruise after dark and chicken rice balls for lunch. Book a heritage hotel inside the old town and leave the car parked.</p>
    <h3>Kuala Selangor</h3>
    <p>Barely an hour from Klang, and perfect for a single day: the view from Bukit Melawati, seafood by the river, and an evening boat through the mangroves to see the fireflies light up the trees.</p>
    <p class="pull">Three days, no passport, and back at work without jet lag.</p>
    <h2>A short flight away</h2>
    <h3>Penang</h3>
    <p>George Town’s street art, clan houses and shophouses, the best hawker food in the country, and Penang Hill for the sunset. Under an hour by air, or four by road.</p>
    <h3>Langkawi</h3>
    <p>The cable car and Sky Bridge above the rainforest, a boat through the Kilim mangroves, island hopping and sunset on the beach. December to March is the driest time of the year, and the island is duty-free.</p>
    <h3>Kota Kinabalu</h3>
    <p>A morning at Kinabalu Park below Mount Kinabalu, an afternoon on the islands just off the coast, and seafood at the night market as the sun goes down over the South China Sea. Worth an extra day of leave.</p>
    <h2>The east coast, from March</h2>
    <p>From November to February the monsoon reaches the east coast, and many resorts on Redang, Perhentian and Tioman close for the season. Keep the islands for March to October.</p>
    <h2>Before you go</h2>
    <ul><li>Book hotels early: rooms in Penang, Melaka and the highlands fill fast over a long weekend.</li><li>Leave before the rush. Roads out of the Klang Valley are busiest on the evening before a holiday.</li><li>Flying is often the faster choice for Penang, Langkawi and Kota Kinabalu.</li></ul>''',
    cta=('Plan a long weekend', 'Tell us where you’d like to go and how many of you are travelling, and we’ll book the flights, hotel and transfers.', 'services.html', 'Travel services')),

  dict(slug='hari-raya-2027', cat='dest', seo='Hari Raya Holiday Packages 2027 from Malaysia: 5 Tours for the Raya Break', title='Hari Raya 2027: five trips for the Raya break',
    lead='Hari Raya Aidilfitri is expected on 10 March 2027, and with it comes one of the longest breaks of the year. These are five group tours that leave in the Raya weeks.',
    excerpt='Five group tours that leave in the Raya weeks of March 2027.',
    date='3 November 2026', updated='29 December 2026', read='5 min read', img='jr-raya.jpg', alt='The white domes and minarets of the Sheikh Zayed Grand Mosque in Abu Dhabi at dusk',
    body='''<p>Hari Raya Aidilfitri 2027 is expected on Wednesday 10 March. The March school break falls in the same week. Add a few days of annual leave and you have a week or more: time for spring in Korea, balloons over Cappadocia or the Pyramids of Giza.</p>
    <p>These five group tours leave in the Raya weeks, before and after the holidays, with return flights from Kuala Lumpur, hotels, meals and a tour leader arranged.</p>
    <h2>At a glance</h2>
    <table class="data-table"><thead><tr><th scope="col">Tour</th><th scope="col">Length</th><th scope="col">Departs</th></tr></thead><tbody><tr><td>Seoul, Nami Island and Mount Sorak</td><td>6 days</td><td>6, 9, 10, 11 Mar</td></tr><tr><td>Türkiye</td><td>9 days</td><td>4, 6, 9, 16, 18 Mar</td></tr><tr><td>Dubai and Abu Dhabi</td><td>6 days</td><td>6, 7, 9, 10, 11, 23 Mar</td></tr><tr><td>Egypt and the Nile</td><td>9 days</td><td>3, 7, 17 Mar</td></tr><tr><td>Bali and Lovina</td><td>5 days</td><td>10, 19 Mar</td></tr></tbody></table>
    <p>Departures open for booking on 29 December 2026. Ask us which still have seats.</p>
    <h2>1. South Korea in early spring</h2>
    <p>March in Korea is cool and crisp, a welcome change from home. Nami Island, the cable car in Seoraksan, a day at Everland and Gyeongbokgung Palace in hanbok. With four departures in the Raya week, it is an easy trip to fit into the holidays. <a href="tour-gd-korea.html">See the Korea tour</a>.</p>
    <h2>2. Türkiye</h2>
    <p>Spring arrives in March. The Blue Mosque and Hagia Sophia in Istanbul, the white terraces of Pamukkale and balloons over Cappadocia at dawn. <a href="tour-gd-turkiye.html">See the Türkiye tour</a>.</p>
    <h2>3. Dubai and Abu Dhabi</h2>
    <p>The last weeks of the cool season, and six days that fit neatly into the holiday: the Burj Khalifa, a desert safari with dinner at a Bedouin camp, and the Sheikh Zayed Grand Mosque in Abu Dhabi. <a href="tour-gd-dubai.html">See the Dubai tour</a>.</p>
    <h2>4. Egypt and the Nile</h2>
    <p>Go before the heat of summer: the Pyramids and the Grand Egyptian Museum, three nights on the Nile from Aswan to Luxor, Abu Simbel and Alexandria. <a href="tour-gd-egypt.html">See the Egypt tour</a>.</p>
    <h2>5. Bali and Lovina</h2>
    <p>A short break for the middle of the week: five days, a three-hour flight and no jet lag. Uluwatu on its cliff, the market at Ubud, dolphins off Lovina at dawn and sunset at Tanah Lot. The rains begin to ease in March. <a href="tour-gd-bali.html">See the Bali tour</a>.</p>
    <p class="pull">One long break, five ways to spend it.</p>
    <h2>Prefer the water?</h2>
    <p>A northern lights voyage along the Norwegian coast leaves on 5 and 16 March, and a Yangtze River cruise through the Three Gorges leaves Kuala Lumpur on 11 and 27 March. Ask us about these and other <a href="services.html#cruises">cruises</a>.</p>
    <h2>Book early</h2>
    <p>Fares for the Raya weeks rise early. Confirming in January gives the best choice of dates and flights.</p>''',
    cta=('Plan your Raya trip', 'Tell us your dates and who is travelling, and we’ll suggest the departure that fits around your family’s Raya.', 'tours.html', 'Browse tours')),

  dict(slug='yunnan-spring-2027', cat='dest', seo='Yunnan in March and April 2027: Dali, Lugu Lake and Meili Snow Mountain', title='Yunnan in spring: snow peaks and a quiet lake',
    lead='Nine days from Dali to Meili Snow Mountain, flying direct from Subang on 2 March and 20 April 2027.',
    excerpt='Blossom in Dali, still water at Lugu Lake, and first light on Meili Snow Mountain.',
    date='29 December 2026', read='3 min read', img='yn-hero.jpg', alt='Lugu Lake and its islands under a clear blue sky',
    body='''<p>Spring reaches Yunnan in layers. In Dali the days are mild and the trees are in blossom. A few hours north, Shangri-La still has winter in the air. <a href="tour-yunnan.html">Golden Peak, Hidden Lake</a>, our own tour, takes in both in nine days.</p>
    <h2>Start gently, in Dali</h2>
    <p>After a night in Kunming, we drive to Dali for an evening in the lantern-lit old town and a banquet of local Bai dishes.</p>
    <h2>A morning on Lugu Lake</h2>
    <p>Stay in a lakeside guesthouse, watch for sunrise, then cross to Liwubi Island in a traditional dugout boat.</p>
    <h2>Lijiang, on foot</h2>
    <p>Canals, cobbles and timber houses in a UNESCO-listed old town, then the Lijiang imperial feast.</p>
    <h2>Up to Shangri-La</h2>
    <p>Turn the giant prayer wheel in Dukezong, and take photos in Tibetan dress by Napa Lake.</p>
    <h2>Waiting for gold</h2>
    <p>At Meili Snow Mountain, first light can turn the peaks gold. It needs a clear sky, so nobody can promise it, but we’ll be up early and waiting.</p>
    <figure class="inline-fig"><img src="assets/yn-card.jpg" alt="First light turning the peaks of Meili Snow Mountain gold" width="536" height="429" loading="lazy"></figure>
    <h2>The way home</h2>
    <p>Walk the cliffside skywalk at Balagezong, take the high-speed train to Kunming, and stop at Dounan, Asia’s largest flower market.</p>
    <h2>What to pack</h2>
    <ul><li><b>Layers:</b> Dali is around 7 to 20°C in March, Shangri-La about −3 to 9°C, with some snow.</li><li><b>For the plateau:</b> a warm jacket, gloves, sunglasses and sunscreen.</li><li><b>Take it slowly:</b> Shangri-La and Deqin are above 3,000m. If you have a heart or lung condition, speak to your doctor before booking.</li></ul>
    <p>For more on altitude and packing, see our <a href="journal-yunnan.html">first-timer’s guide to Yunnan</a>.</p>
    <h2>March or April?</h2>
    <p>Choose 2 March for crisp air and a better chance of snow, or 20 April for milder days.</p>''',
    cta=('Golden Peak, Hidden Lake', 'Both departures include direct Batik Air flights from Subang, seven nights’ stay, most meals and a tour leader from Kuala Lumpur.', 'tour-yunnan.html', 'See the full itinerary')),

  dict(slug='yunnan', cat='dest', seo='Yunnan Travel Guide for First-Timers: Altitude, Packing and When to Go', title="A first-timer’s guide to Yunnan’s high country",
    lead='Kunming, Lijiang and Shangri-La climb from a mild spring city to the edge of the Tibetan plateau in a single trip. A little preparation makes the first days much easier.',
    excerpt='Kunming, Lijiang and Shangri-La, and how to enjoy the climb.',
    date='2 October 2026', read='5 min read', img='jr-yunnan.jpg', alt='Black Dragon Pool in Lijiang, with Jade Dragon Snow Mountain behind',
    body='''<p>Yunnan is one of the most rewarding routes we run, and one of the most surprising for first-time visitors. The province rises in steps. Most tours start in Kunming, move up through Dali and the old town of Lijiang, then climb again to Shangri-La, where the air is thinner and the views open onto snow peaks and monastery roofs. Ours goes higher still, to Deqin below Meili Snow Mountain.</p>
    <p>None of this is difficult for a healthy traveller, but it does change how you pace the first few days. Here is what we tell every group before they fly.</p>
    <h2>The route, step by step</h2>
    <p>The altitude rises gradually along the usual route, which gives your body time to adjust.</p>
    <table class="data-table"><thead><tr><th scope="col">City</th><th scope="col" class="r">Approx. altitude</th></tr></thead><tbody><tr><td>Kunming</td><td class="r">1,900 m</td></tr><tr><td>Dali</td><td class="r">2,000 m</td></tr><tr><td>Lijiang</td><td class="r">2,400 m</td></tr><tr><td>Lugu Lake</td><td class="r">2,700 m</td></tr><tr><td>Shangri-La</td><td class="r">3,200 m</td></tr><tr><td>Deqin, for Meili Snow Mountain</td><td class="r">3,400 m</td></tr></tbody></table>
    <h2>Take the first day slowly</h2>
    <p>At Shangri-La’s height, a mild headache or shortness of breath on the stairs is common on the first day. Walk at an easy pace, drink plenty of water, and skip alcohol on the first night. Most people feel settled by the second morning.</p>
    <p class="pull">Walk slowly, drink water, and let the first afternoon be an easy one.</p>
    <div class="callout">If you have a heart or lung condition, or any concern about altitude, speak to your doctor before you travel. On tour, tell your tour leader straight away if you feel unwell.</div>
    <h2>Dress in layers</h2>
    <p>Mornings and evenings are cold at altitude, even when the afternoon sun feels warm. The sun is also much stronger up high, so cover up and use sunscreen even on cool, bright days.</p>
    <h2>What to pack</h2>
    <ul><li>A warm jacket or down layer, plus a fleece or jumper</li><li>Comfortable walking shoes with good grip</li><li>Sunscreen, sunglasses, a hat and lip balm</li><li>A reusable water bottle</li><li>Your own medication, with enough for the whole trip</li><li>A universal plug adaptor and a power bank</li></ul>
    <h2>When to go</h2>
    <p>Spring and autumn are the favourites, with clear skies and comfortable days. Winter brings crisp, quiet days in Shangri-La but cold nights. Summer is the rainy season, when the hills turn green and the crowds thin out.</p>''',
    cta=('Travel to Yunnan with us', 'Golden Peak, Hidden Lake is our nine-day Yunnan tour: Dali, Lugu Lake, Lijiang, Shangri-La and sunrise on Meili Snow Mountain, with a tour leader from Kuala Lumpur.', 'tour-yunnan.html', 'See the tour')),

  dict(slug='qinghai-gansu', cat='dest', seo='Qinghai and Gansu Travel Guide: Zhangye, Dunhuang and Chaka Salt Lake', title='Qinghai and Gansu: a Silk Road in colour',
    lead='Striped mountains, desert dunes, cave murals and a salt lake that mirrors the sky. Northwest China packs more landscape into ten days than almost anywhere we go.',
    excerpt='Rainbow mountains, the Mogao Caves and the sky mirror of Chaka.',
    date='24 October 2026', read='6 min read', img='qg-chaka.jpg', pos='50% 12%', alt='A traveller in a red scarf reflected in the still water of Chaka Salt Lake',
    body='''<p>Most people arrive in Lanzhou knowing one picture: the striped hills of Zhangye. They leave with ten. The route through Gansu and Qinghai follows the old Hexi Corridor, the narrow passage the Silk Road took between the mountains and the desert, then climbs onto the Qinghai plateau and its great lakes.</p>
    <h2>The highlights, in the order you meet them</h2>
    <ul><li><b>Zhangye Danxia.</b> Bands of red, orange and cream sandstone, at their richest in the late afternoon light.</li><li><b>Jiayuguan.</b> The fortress at the western end of the Great Wall, where the desert begins.</li><li><b>The Mogao Caves.</b> Hundreds of Buddhist cave temples near Dunhuang, painted over a thousand years and listed by UNESCO.</li><li><b>Mingsha Mountain and Crescent Spring.</b> Tall dunes around a small spring-fed lake that has survived the desert for centuries.</li><li><b>Chaka Salt Lake.</b> On a still day the shallow water turns into a mirror of the sky.</li><li><b>Qinghai Lake.</b> China’s largest lake, high on the plateau, ringed by grassland and, in summer, yellow rapeseed fields.</li></ul>
    <p class="pull">Ten days, five landscapes, one of the great journeys in Asia.</p>
    <h2>Altitude, briefly</h2>
    <p>The Gansu half of the trip is low and dry. The Qinghai half is high: Chaka and Qinghai Lake both sit at around 3,000 metres or more. Most healthy travellers manage well if they walk slowly, drink plenty of water and keep the first evening on the plateau quiet.</p>
    <div class="callout">If you have a heart or lung condition, speak to your doctor before booking. Your tour leader will check in with the group as the route climbs.</div>
    <h2>A few things worth knowing</h2>
    <ul><li>Entry to the Mogao Caves is limited and booked ahead, and photography is not allowed inside the caves.</li><li>Distances are long. Expect several half-days on the coach, broken up by stops along the way.</li><li>The desert is hot by day and cool at night, even in summer. Pack a light jacket.</li><li>Sun protection matters on the dunes and on the salt lake, where the light reflects back up.</li></ul>
    <h2>When to go</h2>
    <p>The season runs from late spring to early autumn. July and August bring the rapeseed flowers at Qinghai Lake; September brings clear skies and fewer crowds. Winter is very cold on the plateau, and some sights close or shorten their hours.</p>''',
    cta=('Travel to Qinghai and Gansu with us', 'Our ten-day group tour covers the full route, from Lanzhou through Dunhuang to Qinghai Lake, with flights, hotels and meals arranged.', 'tour-qinghai-gansu.html', 'See the tour')),

  dict(slug='company-trips', cat='corp', seo='Company Trips Abroad from Malaysia: Five Short-Haul Destinations', title='Company trips abroad: five short-haul favourites',
    lead='An overseas company trip does not need a long flight. These five destinations are a short hop from Kuala Lumpur, easy on entry rules for Malaysians, and full of things a group can do together.',
    excerpt='Five overseas destinations a short flight away, for team trips and incentives.',
    date='12 October 2026', read='5 min read', img='jr-company-trips.jpg', alt='Round basket boats on the river at Cam Thanh, near Hoi An',
    body='''<p>Overseas company trips used to mean a long-haul reward for a handful of top performers. More companies now take the whole team somewhere close for four or five days, and get the same lift with far less planning. These are the places our corporate groups ask for most.</p>
    <h2>1. Da Nang and Hoi An, Vietnam</h2>
    <p>Under three hours away, with beach resorts that handle large groups, Hoi An’s lantern-lit old town for a group dinner, basket boats at Cam Thanh and the Golden Bridge at Ba Na Hills. Good value, and easy to love. <a href="tour-gd-vietnam.html">See our Da Nang tour</a>.</p>
    <h2>2. Taipei, Taiwan</h2>
    <p>Night markets for every taste, Jiufen and Shifen for a day out, and hot-spring resorts in Yilan for the evening after. Short, safe and built around food, which suits teams of every age. <a href="tour-gd-taiwan.html">See our Taipei tour</a>.</p>
    <h2>3. Seoul, South Korea</h2>
    <p>Gyeongbokgung in hanbok makes the group photo, Nami Island and Everland fill the days, and Korean barbecue fills the evenings. Spring blossom and autumn colour are the best seasons. <a href="tour-gd-korea.html">See our Korea tour</a>.</p>
    <h2>4. Hokkaido, Japan</h2>
    <p>Snow from December to February is a novelty Malaysian teams remember for years, and summer brings flower fields and cool air. Hot-spring hotels make an easy setting for an awards night. <a href="tour-gd-hokkaido.html">See our Hokkaido tour</a>.</p>
    <h2>5. Zhangjiajie, China</h2>
    <p>For teams that like a challenge: the glass bridge over the canyon, the cliff walkway on Tianmen Mountain and the sandstone pillars of the national park. Chinese-speaking guides and familiar food keep it relaxed. <a href="tour-ap-zhangjiajie.html">See our Zhangjiajie tour</a>.</p>
    <p class="pull">Four or five days, one short flight, and a story the whole team shares.</p>
    <h2>Making it work for a group</h2>
    <ul><li>Fix the dates early: group seats on the right flights go first</li><li>Check passports and entry rules for every traveller, including staff of other nationalities</li><li>Plan one shared highlight, such as a gala dinner or a private activity</li><li>Confirm everyone’s dietary needs with every restaurant</li><li>Leave free time in the programme; people remember a trip better when they are not rushed</li></ul>
    <p>We plan company trips for groups of every size, with one point of contact from the first brief to the flight home.</p>''',
    cta=('Plan a company trip with us', 'Send us your group size, dates and budget, and we’ll come back with options and an itemised quotation.', 'corporate.html', 'Corporate travel')),

  dict(slug='hokkaido', cat='dest', seo='Best Time to Visit Hokkaido: A Season-by-Season Guide', title='Hokkaido through the seasons',
    lead='Japan’s northern island changes completely from one season to the next. Here is how to choose the Hokkaido that suits you.',
    excerpt='Snow festivals, lavender fields and early autumn colour.',
    date='18 October 2026', read='5 min read', img='jr-hokkaido.jpg', alt='Lavender and flower fields in Furano in summer',
    body='''<p>Hokkaido is the Japan many travellers fall for on a second trip: wide skies, lakes and volcanoes, hot springs, and seafood that is hard to match anywhere. It is also strongly seasonal, so the first question is not where to go but when.</p>
    <h2>Winter: December to February</h2>
    <p>Deep, dry snow, ski resorts and hot-spring towns. The Sapporo Snow Festival, held in early February, fills the city with giant snow and ice sculptures. Further northeast, drift ice reaches the coast in late winter. Days are short and very cold, so dress for it and the season is magical.</p>
    <h2>Spring: April to May</h2>
    <p>Cherry blossom arrives later than in the rest of Japan, usually from late April into early May. The snow melts from the lower hills, and the crowds are lighter than in Tokyo or Kyoto during blossom season.</p>
    <h2>Summer: June to August</h2>
    <p>Mild and comfortable, a welcome change from Malaysian heat. Furano’s lavender fields are at their best from early to late July, with flower farms in bloom across the hills of Biei. This is a good season for families and for anyone who likes to walk.</p>
    <p class="pull">Choose the season first. The rest of the trip follows.</p>
    <h2>Autumn: September to October</h2>
    <p>Autumn colour starts earlier here than anywhere else in Japan, beginning in the mountains in late September and moving down to the cities through October. Clear days, crisp mornings and the start of the seafood season make it a quiet favourite.</p>
    <h2>Good to know</h2>
    <ul><li>Distances are larger than they look on the map; a tour with coach transfers saves a lot of effort.</li><li>Many hot-spring baths have house rules, including tattoo policies. Your tour leader will brief you.</li><li>Pack for the season: proper winter boots in the snow months, light layers in summer.</li></ul>''',
    cta=('Travel to Hokkaido with us', 'Our Hokkaido Delight tour covers Noboribetsu, Lake Toya, Otaru and Sapporo, with flights, hotels and meals arranged.', 'tour-gd-hokkaido.html', 'See the tour')),

  dict(slug='documents', cat='tips', seo='Passport, Visa and Travel Insurance Checklist for Malaysians', title='Passport, visa, insurance: sort these first',
    lead='Three things decide whether a trip starts smoothly. Check them before you pay a deposit, not the week before you fly.',
    excerpt='The three things to check before you pay a deposit.',
    date='2 September 2026', read='4 min read', img='airport.jpg', alt='Two travellers with a suitcase in an airport terminal',
    body='''<p>Most travel problems we help clients solve could have been avoided with ten minutes of checking at the start. Before you commit to a trip, look at these three things.</p>
    <h2>1. Your passport</h2>
    <ul><li><b>Validity.</b> Many countries require your passport to be valid for at least six months after the date you arrive. Check the expiry date now, not at the airport.</li><li><b>Blank pages.</b> Some countries need one or two clean pages for stamps or visa stickers.</li><li><b>Condition.</b> A damaged passport, with water marks or a loose page, can be refused. If in doubt, renew it.</li><li><b>Names.</b> The name on your flight booking must match your passport exactly.</li></ul>
    <h2>2. Your visa and entry rules</h2>
    <p>Entry rules change, sometimes with little notice, and they depend on your nationality and the purpose of your trip. Even where no visa is needed, some countries now ask travellers to register online before they fly: for Malaysians, that includes Korea’s K-ETA, Australia’s ETA, New Zealand’s NZeTA and the UK’s ETA. Check the official requirements for every country on your route, including any you only transit through.</p>
    <p class="pull">Check the passport, the entry rules and the insurance, in that order.</p>
    <div class="callout">When you book a tour with us, we confirm the visa and entry requirements for your passport, and we can handle the application where a visa is needed.</div>
    <h2>3. Your travel insurance</h2>
    <ul><li><b>Buy it when you pay the deposit.</b> That way cancellation cover protects you from the start, not just once you travel.</li><li><b>Declare medical conditions.</b> An undeclared pre-existing condition can void a claim.</li><li><b>Check the activities.</b> Skiing, hot-air balloons and trekking at altitude are not always covered as standard.</li><li><b>Keep the policy handy.</b> Save the emergency number and policy number on your phone and on paper.</li></ul>
    <h2>A simple checklist</h2>
    <ul><li>Passport valid for six months or more after arrival</li><li>Entry requirements checked for every country, including transits</li><li>Visa or online registration done, where needed</li><li>Insurance bought, with medical conditions declared</li><li>Copies of all documents saved on your phone and with family at home</li></ul>''',
    cta=('Let us handle the paperwork', 'Visa applications, travel insurance and document checks, arranged together with your booking.', 'services.html#visa', 'Travel services')),

  dict(slug='packing', cat='tips', seo='How to Pack Light for a Two-Week Group Tour', title='Packing light for a two-week tour',
    lead='One suitcase, three climates and a lot of hotel changes. How to pack for a long group tour without dragging half your wardrobe around.',
    excerpt='One suitcase, three climates, and what our tour leaders bring.',
    date='20 August 2026', read='4 min read', img='mapdesk.jpg', alt='A map, camera, notebook and sunglasses laid out on a desk',
    body='''<p>On a long tour you check in and out of hotels every couple of days, and the coach is usually waiting. A lighter bag makes every one of those mornings easier. Our tour leaders pack the same way every time, and it works.</p>
    <h2>Start with the rules</h2>
    <p>Check your airline’s allowance before you pack: the weight limit for checked bags, the size and weight of cabin bags, and any limits on domestic flights within the tour, which can be stricter than on the international legs.</p>
    <h2>Pack in layers, not outfits</h2>
    <p>Choose a small set of pieces that work together in one or two colours. Layers handle changing weather better than heavy single items: a T-shirt, a long-sleeved top, a fleece or knit, and a light waterproof jacket cover most of what a tour can throw at you.</p>
    <p class="pull">If you are not sure you will wear it, leave it at home.</p>
    <h2>What our tour leaders bring</h2>
    <ul><li>Two pairs of comfortable shoes, one already worn in</li><li>Clothes for about a week, and a small bag of travel detergent</li><li>A light down jacket that packs into its own pocket</li><li>A small day bag for the coach and walking days</li><li>A universal adaptor and a power bank</li><li>Medication in its original packaging, with enough for the whole trip</li><li>A reusable water bottle and a small first-aid pouch</li></ul>
    <h2>Keep these in your hand luggage</h2>
    <ul><li>Passport, tickets and insurance details</li><li>Medication and a change of clothes</li><li>Valuables, chargers and anything fragile</li></ul>
    <h2>Leave room to come home</h2>
    <p>Pack your suitcase about three-quarters full. You will buy something along the way, and a little space saves an anxious repack on the last night.</p>''',
    cta=('Ready for the trip itself?', 'See our current group tours, or tell us where you would like to go and we’ll plan it with you.', 'tours.html', 'Browse tours')),
]

CAT_LABEL = {'dest': 'Destinations', 'tips': 'Travel tips', 'corp': 'Corporate travel'}
for _a in ARTICLES:
    _a['cat_label'] = CAT_LABEL[_a['cat']]
    _a['href'] = f"journal-{_a['slug']}.html"
