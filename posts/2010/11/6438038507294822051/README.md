# Entering The Wonderful World of Geo Location

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2010-11-14T08:01:00.000-08:00
- **Last updated:** 2026-11-20T08:01:28.077-08:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2010/11/entering-wonderful-world-of-geo-location.html](https://honeyvig.blogspot.com/2010/11/entering-wonderful-world-of-geo-location.html)
- **Blogger post ID:** `6438038507294822051`

---

I thought I could not be out-geeked. With a background in radio, and having dabbled in the demo scene on the Commodore 64 and hung out on BBS and IRC for a long time and all the other things normal kids don’t quite get, I thought I was safe in this area.

Then I went to my first WhereCamp, an unconference dealing with geographical issues and how they relate to the world of Web development. Even my A-Levels in Astronomy did not help me there. I was out-geeked by the people who drive and tweak the things that we now consider normal about geo-location on the Web.

Pulling out your phone, find your location and getting directions to the nearest bar is easy, but a lot of work has gone into making that possible. The good news is that because of that effort, mere geo-mortals like you and me can now create geographically aware products using a few lines of code. So, let’s give the geo-community a big hand.

## Why Geo Matters 

First of all, why is it important to consider physical location on this planet (at this moment) when we develop Web products? There are a few answers to this.

The first answer is mobility. The days of people sitting in front of desktop machines at home are over. Sales of mobile devices, laptops and netbooks have overtaken those of bulky stationary computers in the last few years. The power of processors now allows us to use smaller, more mobile hardware to perform the same tasks. So, if people use their hardware on the go, we should bring our systems to them. Which brings us to the second—very important—point: relevance.

Giving the user content that is relevant to the physical space they are in at the moment makes a lot of sense. We are creatures of habit. While we love the reach of the Internet, we also want to be able to find things in our local area easily: people to meet, cafes to frequent, interesting buildings and museums to learn about. The advertising industry—especially of the adult and dating variety—realized this years ago. I am sure you have come across one of the following before:

![Adult personal ads with geo location](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/f7b9f012-39ea-488a-9d45-454d7707e229/adultpersonals.jpg)

I am sure these ads are more successful than the ones that show only user names. That the photos and names are the same for every location doesn’t seem to be a problem (but yes, I noticed it). So how does it all work?

## Getting The User’s Location Via IP 

Every computer on a network has a number that identifies it: its [IP address](https://en.wikipedia.org/wiki/IP_address). The Internet is nothing but a massive network, and your IP number is assigned to you by the service provider that you have used to connect to that network. Because the numbers that service providers assign change from one geographical location to the next (much like telephone numbers), you can make quite a good estimate of where your visitors are from.

To find out where a certain phone number is from, you use a phone book. To find out where an IP is from, you can use the [Maxmind GeoIP database](https://maxmind.com). Maxmind also provides a JavaScript solution that you can use on websites:

```text
`<script type="text/javascript" src="https://j.maxmind.com/app/geoip.js"></script>
<script>
  var info = document.getElementById('info');
  var lat = geoip_latitude();
  var lon = geoip_longitude();
  var city = geoip_city();
  var out = '<h3>Information from your IP</h3>'+
            '<ul>'+
            '<li>Latitude: ' + lat + '</li>'+
            '<li>Longitude: ' + lon + '</li>'+
            '<li>City: ' + city + '</li>'+
            '<li>Region: ' + geoip_region() + '</li>'+
            '<li>Region Name: ' + geoip_region_name() + '</li>'+
            '<li>Postal Code: ' + geoip_postal_code() + '</li>'+
            '<li>Country Code: ' + geoip_country_code() + '</li>'+
            '<li>Country Name: ' + geoip_country_name() + '</li>'+
            '</ul>'
  info.innerHTML = out;
</script>`
```

Copy

![Getting the users geographical location using IP - in this case Sunnyvale, California](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/40ad0056-ed9d-42f5-a636-0eb22599dbff/geolocation.jpg)

This gives you some information on the user ([try it out for yourself](https://isithackday.com/hacks/geo/js-location.html)). The challenge, though, is relevance. Your IP location is the location of the IP that your provider has assigned to you. Depending on your provider, this could be quite a ways off (in my case, I live in London, but my provider used to show me as living in Rochester). Another problem is if you work for a company that uses a [VPN](https://en.wikipedia.org/wiki/Virtual_private_network). At Yahoo, for example, I have to connect to the VPN to read my company email, and I have to choose a location to connect to:

![A VPN client allowing me to connect to different servers around the world](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/901e08f0-f862-4c3f-a8b9-092febda32c0/vpn.jpg)

So, for a solution like the one highlighted above, I would show up as being in a totally different part of the world (which might be useful for watching Internet TV in the UK while I am in the US). IP geo-location, then, is an approximation, not a dead-on science.

## Getting The User’s Location Via The W3C Geo API 

Guessing geographical location via IP is possible, but it can also be pretty creepy. Being able to take advantage of your location is useful, but security-conscious users and people who are generally suspicious of the Internet are not happy with the idea of their movements being monitored by a computer. This makes sense: if I can monitor your whereabouts day and night, I would know where and when to rob your house without you being there.

There are a lot of solutions to the challenge of having good-quality geo-location and maintaining privacy. Google Gears [has a geo-location service](https://code.google.com/apis/gears/api_geolocation.html); Plazes helps you store your location; and Yahoo’s Fire Eagle is probably the most polished way to securely maintain your location on the Web.

The problem with all of these services is that they require the user to either install a plug-in or visit a Web service to update their location. This is not fun; browsers should do the work for you.

We now have a [W3C recommendation for a geo-location API](https://www.w3.org/TR/geolocation-API/) that allows browsers to request the geographical location of the user. This makes it less creepy, and you get real data back.

Firefox 3.5 and above [supports the W3C geo-location API](https://www.mozilla.com/firefox/geolocation/). So does [Safari on the iPhone if you run OS 3.0 or above](https://developer.apple.com/safari/library/documentation/AppleApplications/Reference/SafariWebContent/GettingGeographicalLocations/GettingGeographicalLocations.html). If you use the API, the browser will ask the user whether they want to share their location with your website.

![The geolocation API asks the user if they want to share their location](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/a8f2339a-ee52-4a9a-a1e3-64a954d4ce7c/geowarning.jpg)

Once the user allows you to get their location, you get much more detailed latitude and longitude values. Using the API is very easy:

```text
`// if the browser supports the w3c geo api
if(navigator.geolocation){
  // get the current position navigator.geolocation.getCurrentPosition(

  // if this was successful, get the latitude and longitude function(position){
    var lat = position.coords.latitude;
    var lon = position.coords.longitude;
  },
  // if there was an error function(error){
    alert('ouch');
  });
}`
```

Copy

[Compare the IP and W3C solutions](https://isithackday.com/hacks/geo/js-w3c-location.html) side by side. As you can see, there can be quite a difference in measuring the visitor’s location. The extent of the difference is [shown in the following demo](https://isithackday.com/hacks/geo/distance.php):

[![Difference between IP location and W3C Geo API location](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/6f22d851-1bef-4578-8f44-1b716bcb4a3c/difference.jpg)](https://isithackday.com/hacks/geo/distance.php)

## Converting Latitude And Longitude Back Into A Name [#](https://www.smashingmagazine.com/2010/03/entering-the-wonderful-world-of-geo-location/#converting-latitude-and-longitude-back-into-a-name)

Having more information is nice, but we have lost the name of the city and all the other nice data that came with the Maxmind database. Because the location has changed, we cannot just grab that old data; we have to find a way to convert latitude and longitude coordinates into a name. This process is called “[reverse geo-coding](https://en.wikipedia.org/wiki/Reverse_geocoding),” and several services on the Web allow you to do it. Probably the most well-known is [the geo-names Web service](https://www.geonames.org/export/reverse-geocoding.html), but it has a few issues. For starters, the results are very US-centric.

One freely available but lesser-known reverse geo-coder that works worldwide comes from a surprising source: Flickr. The [flickr.places.findByLatLon](https://www.flickr.com/services/api/flickr.places.findByLatLon.html) service returns a location from a latitude and longitude coordinates. You can [try it out in the app explorer](https://www.flickr.com/services/api/explore/?method=flickr.places.findByLatLon), but by far the easiest way to use it is by using the [Yahoo Query Language](https://developer.yahoo.com/yql) (or YQL). YQL deserves its own article, but let’s just say that, instead of having to authenticate with the Flickr API and read the docs, reverse geo-coding becomes as easy as this:

```text
`select * from flickr.places where lat=37.416115 and lon=-122.0245671`
```

Copy

Using the YQL Web service, you can get the result back as XML or JSON. So, to use the service in JavaScript, all you need is the following:

```text
`<script type="text/javascript" charset="utf-8">
 function getPlaceFromFlickr(lat,lon,callback){
   // the YQL statement
   var yql = 'select * from flickr.places where lat='+lat+' and lon='+lon;

   // assembling the YQL webservice API
   var url = 'https://query.yahooapis.com/v1/public/yql?q='+
              encodeURIComponent(yql)+'&format=json&diagnostics='+
              'false&callback='+callback;

   // create a new script node and add it to the document
   var s = document.createElement('script');
   s.setAttribute('src',url);
   document.getElementsByTagName('head')[0].appendChild(s);
 };

 // callback in case there is a place found
 function output(o){
   if(typeof(o.query.results.places.place) != 'undefined'){
     alert(o.query.results.places.place.name);
   }
 }

 // call the function with my current lat/lon
 getPlaceFromFlickr(37.416115,-122.02456,'output');
</script>`
```

Copy

Combine that with the other services, and we get a [more detailed result and can put a name to the coordinates](https://isithackday.com/hacks/geo/distance-info.php):

[![adding the flickr reverse geocode we can get a name for a lat and lon pair](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/ef9e60be-ecb1-4ac2-83c2-1d77cfef80b1/reversegeocode.jpg)](https://isithackday.com/hacks/geo/distance-info.php)

## The Trouble With Latitude And Longitude 

While latitude and longitude coordinates are a good way to describe a location on Earth, it is also ambiguous. The coordinates could represent either the centre of a city or a point of interest (such as a museum or a pub) in that spot.

### WOEID to the Rescue 

To work around the problem, Yahoo and Flickr (and soon will Twitter) support another way to pinpoint a location. The [Where On Earth Identifier](https://developer.yahoo.com/geo/geoplanet/guide/concepts.html) (or WOEID) is a more granular way to describe locations on Earth. Because Flickr supports it, we can easily get get photos from a particular area:

```text
`select * from flickr.photos.search where woe_id in (
  select place.woeid from flickr.places where lat=37.416115 and lon=-122.02456
)`
```

Copy

Using this and [a few lines of JavaScript](https://isithackday.com/hacks/geo/flickr-yql-reverse-geocoding-photos.html), showing geo-located photos is pretty easy:

[![Photos from a geographical location using YQL and Flickr](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/21a281f7-34e8-4d8f-8770-370007ceed32/geolocated-photos.jpg)](https://isithackday.com/hacks/geo/flickr-yql-reverse-geocoding-photos.html)

This has also been wrapped in a [simple-to-use YQL solution](https://isithackday.com/hacks/geo/yql-photolist.html). The following code will display 10 photos of Paris:

```text
`<script>
  function photos(o){
    var container = document.getElementById('photos');
    container.innerHTML = o.results;
  }
</script>
<script src="https://query.yahooapis.com/v1/public/yql?q=
select%20*%20from%20flickr.photolist%20where%20location%3D%22paris%2Cfr
%22%20and%20text%3D%22%22%20and%20amount%3D10&format=xml&
env=store%3A%2F%2Fdatatables.org%2Falltableswithkeys&callback=photos">`
```

Copy

You can also [play with this in the YQL console](https://developer.yahoo.com/yql/console/?q=select%20*%20from%20flickr.photolist%20where%20location%3D%22paris%2Cfr%22%20and%20text%3D%22%22%20and%20amount%3D10&env=store%3A%2F%2Fdatatables.org%2Falltableswithkeys).

## Why Not Search For The Location’s Name? [#](https://www.smashingmagazine.com/2010/03/entering-the-wonderful-world-of-geo-location/#why-not-search-for-the-location-s-name)

The main question about implementations such as the one above is why couldn’t we just do a search on Flickr for the city, instead of doing all the complex geo-lookups? The reason is false positives. Take Paris, for example: if you want to show photos of Paris on a travel website, you don’t want Paris Hilton to show up in there. Same goes for Jack London. You may also want to show photos of London, England, not London, Ontario. Geographic data is full of these kinds of gotchas, and the term for finding the right one is “disambiguation.” See the [Wikipedia article on “Victoria”](https://en.wikipedia.org/wiki/Victoria_%28geographical_disambiguation%29) to see just how many geographical contexts this term can have.

## Turning Text Into Geo-Data 

Finding a visitor’s geographic location is all well and good, but it doesn’t mean much if you can’t link it to information for that area. This is where it gets tricky. For Flickr (and soon Twitter), this is easy, because both services are able to attach geographical locations to the content you put in them. This is not so for most of the information on the Web, though, and this is when we resort to clever algorithms, machine-learning, pattern-matching and all the other think-tank stuff that computers and the scientists in front of them do.

Say you want to identify the geographical locations that a particular text or Web page talks about. Yahoo offers a service for that called [Placemaker](https://developer.yahoo.com/geo/placemaker/), and it is pretty easy to use. You need to get a [developer key](https://developer.yahoo.com/wsregapp/) and send this as `appid`, send a text as `documentContent`, define the type of the text as `documentType` and define the type of data you want back as `outputType`. All of this needs to be sent as a `POST` to `[https://wherein.yahooapis.com/v1/document](https://wherein.yahooapis.com/v1/document)`:

```text
`<form action="https://wherein.yahooapis.com/v1/document" method="post">
  <textarea id="text" name="documentContent">Hi there, I am Chris.
    I live in London, I am currently in Sunnyvale and will soon be in
    Atlanta and Las Vegas.</textarea>
  <div><input type="submit" name="sub" value="get locations"></div>
  <input type="hidden" name="appid" value="{YOUR_APP_ID}">
  <input type="hidden" name="documentType" value="text/plain">
  <input type="hidden" name="outputType" value="xml">
</form>`
```

Copy

You can [try this out yourself](https://isithackday.com/hacks/geo/simple-placemaker.php). Using PHP to call the API instead of a simple form, you can even format the output nicely. See it in action [here](https://isithackday.com/hacks/geo/placemaker.php):

[![finding locations in a text and showing them on a map using Yahoo Placemaker](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/07036298-271e-4c8e-87e4-ccd4178d8ae4/placemaker-results.jpg)](https://isithackday.com/hacks/geo/simple-placemaker.php)

While developers who have played around with Web services won’t find Placemaker hard to use, the service can be daunting for the average developer. That is why I built [GeoMaker](https://icant.co.uk/geomaker) some time ago. GeoMaker allows you to enter a text or URL, select the locations you want to include in the final outcome, and get the locations either as a map to copy and paste or as micro-formats.

[![Geomaker in action](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/22fea648-c673-4e04-9a9f-92977e9b8780/geomaker.jpg)](https://icant.co.uk/geomaker/index.php)

However, because there is also a YQL solution for using PlaceMaker in JavaScript, we can do the same with a few lines of client-side code to enhance an HTML document. Check out the following example:

[![A map created from geographical locations in a text](https://archive.smashing.media/assets/344dbf88-fdf9-42bb-adb4-46f01eedd629/e1a5c301-0c84-4e25-93f2-1253b6a273fc/textandmap.jpg)](https://isithackday.com/hacks/geo/addmap.html)

To use this, you need three things: a text with geographical locations in them in an element with an ID, a Google Maps API key ([which you can get here](https://code.google.com/apis/maps/signup.html)) and the following few lines of code:

```text
`<script src="https://github.com/codepo8/geotoys/raw/master/addmap.js"></script>
<script>
addmap.config.mapkey = 'COPY YOUR API KEY HERE';
addmap.analyse('content');
</script>`
```

Copy

This makes it incredibly easy to give your visitors a sense of what part of the world a text is related to.

## Adding Maps To Your Documents 

Online maps have been around for a while now (and Google Maps was instrumental in the rise of AJAX), and many providers out there allow you to add maps to your documents. Google is probably the leader, but Yahoo also has maps, as does Microsoft and many more. There is even a fully open map service called [Open Street Maps](https://www.openstreetmap.org/), which has been [instrumental in the recent rescue efforts in Haiti](https://www.opengeodata.org/2010/01/24/osm-the-default-map-in-haiti/).

If you want interactive maps, probably the easiest thing to use is [Mapstraction](https://www.mapstraction.com/), which is a JavaScript library that does away with the discrepancies between the various map providers and gives you a single interface for all of them. 24ways published a [good introduction to it](https://24ways.org/2007/get-to-grips-with-slippy-maps) three years ago.

Probably the simplest way to show a map that supports markers and paths in your document without having to dive into JavaScript is the [Google static maps API](https://code.google.com/apis/maps/documentation/staticmaps/). It creates maps as images, and all you need to do is provide the map information in the `src` URI of the image. For example, in the script example above, this would be:

```text
`https://maps.google.com/maps/api/staticmap?
sensor=false
&size=200x200
&maptype=roadmap
&key=YOUR_MAP_KEY
&markers=color:blue|label:1|37.4447,-122.161
&markers=color:blue|label:2|37.3385,-121.886
&markers=color:blue|label:3|37.3716,-122.038
&markers=color:blue|label:4|37.7792,-122.42`
```

Copy

You can define the size and type of the map. If all you provide is the location of markers, the API will automatically find the right zoom level and area to ensure that all markers are visible. Google’s website even offers a detailed [tool to create static maps](https://github.com/googlemaps/js-v2-samples), including markers and paths.

## Geo Is A Space To Watch 

I hope this has given you some insight into all of the things you can do to bring the earth to your product and to put your product on the map. Geo-location and geo-aware services are already huge, and they’ll be even more important this year. There will be more services—some mobile providers are ready to roll out new hardware and software—and now you can be a part of it.

What the geo-world needs now is a designer’s eye, and this is where you can help the geo-geeks create apps that matter, that look great and that make a difference in our visitors’ lives. For inspiration, check out [Mapumental](https://youtube.com/watch?v=vVZkHuomqfM), which allows you to pinpoint a place to live in London, or see how Google Earth and some 3-D Objects allow you to race a milk truck on real map data.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
