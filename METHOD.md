# How the map is made

1. **Photos with GPS.** All photos and videos in the catalog (the drives, the Mac, the iPhone camera roll and iCloud Photos) that have a latitude, longitude and a capture time after 2003. A file that exists in several places is counted once (matched by its content hash).
2. **Order.** Sorted by capture time.
3. **Stops.** Consecutive photos less than 25 km apart merge into one stop. A stop keeps its average position, first and last date, photo count and country.
4. **Legs.** Each pair of consecutive stops is one leg, drawn as a curve with an arrow in the middle. Colour shows the year of the arrival.
5. **Kilometres travelled.** The sum of straight-line (great-circle) distances between consecutive stops in the chosen range. It is a lower bound: it ignores detours and the route actually flown or driven.
6. **Countries lit up.** The country of each stop in the range, from the reverse-geocoded country code in the catalog.

## Limits

- A flight with no photo in the air is one straight leg. Stopovers without photos do not show.
- Photos without GPS are not drawn. The catalog also has guessed countries for them, but those guesses are deliberately not used here.
- If a phone's clock or time zone was wrong, a photo can land on the wrong day.
- The iCloud import was still running when this was built, so older years may fill in on the next rebuild.

## Privacy

`index.html` rounds every position to 0.1 degree (about 11 km) before it is written, so it shows cities and regions, not addresses.
