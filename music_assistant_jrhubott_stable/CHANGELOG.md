# Changelog

## 2.11.3.post202612291758

Built 2026-12-29 18:16 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/b0348a2b11f09f73240f094278c1fbaf24cf9bc6) (b0348a2b1)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/b2f0a313fcad49967e4e51dd3662f38719d02fb6) (b2f0a313f)

### My changes

None in this build.

### Upstream changes

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.3

#### Frontend: 2 commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/09baf4af01b2...b2f0a313fcad))

- Ask before signing in to a server that is new on this device (#3819) ([e2b69f1](https://github.com/music-assistant/frontend/commit/e2b69f1912636191b538791aab6fbb305b0c31cb))
- Use a saved sign-in only for the server it belongs to (#3817) ([4be1b5b](https://github.com/music-assistant/frontend/commit/4be1b5be03648b4aeb9e27ebdcdbeb695bf2f883))

## 2.11.3.post202612280626

Built 2026-12-28 06:52 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/b0348a2b11f09f73240f094278c1fbaf24cf9bc6) (b0348a2b1)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/09baf4af01b22e3621f1a899a78a5295ad225a7a) (09baf4af0)

### My changes

None in this build.

### Upstream changes

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.3

#### Server: 48 commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/eb406243af76...b0348a2b11f0))

- Fix radio stations that are slow to answer not starting (#9510) ([b219a61](https://github.com/music-assistant/server/commit/b219a61c03eba898622533daacf8b08ea3f55b51))
- ⬆️ Update music-assistant-frontend to 2.17.405.post3 (#9509) ([dc9421c](https://github.com/music-assistant/server/commit/dc9421ca2b1235d547372d39334fccbd8c6fdf16))
- Fix Spotify podcast episodes sometimes starting partway through (#9503) ([71b2690](https://github.com/music-assistant/server/commit/71b2690d9ec6153022fcf1fb905961d8b2389803))
- Fix lossless playback staying silent on some Google Cast speakers (#9488) ([1dac66f](https://github.com/music-assistant/server/commit/1dac66f54effba5c0e812385369b7c2bbd8f0784))
- Round volume reported by Home Assistant and DLNA players (#9485) ([6008a07](https://github.com/music-assistant/server/commit/6008a078ac292a202bf742dbc89d5c26048038d0))
- Keep live stream now-playing info up to date on players without a position (#8908) ([50de7d4](https://github.com/music-assistant/server/commit/50de7d4a7f07367666b399cc74f050a055d702d4))
- Reconnect a browser or app player when its user's access changes (#9501) ([d06043e](https://github.com/music-assistant/server/commit/d06043e58c9983d057723314595c1f19cad04c8e))
- Count a password sign-in attempt from the moment it starts (#9499) ([69d468c](https://github.com/music-assistant/server/commit/69d468c6cedfc1279e93541d835dd914663efc2c))
- Fix a short dropout at the start of Spotify tracks on a Raspberry Pi 5 (#9480) ([7fcbe72](https://github.com/music-assistant/server/commit/7fcbe728a772ab1cddbc60a000b750d6329e72f9))
- Show embedded covers from a WebDAV share when Verify SSL is off (#9471) ([e2f5d66](https://github.com/music-assistant/server/commit/e2f5d6657125a68f2baba67b1db5e4b995b4d306))
- Bring WiiM speakers back as their own players after the main speaker of their set is removed (#9452) ([ae78862](https://github.com/music-assistant/server/commit/ae78862f5bfcc1b62be27f882a3742192a5cac64))
- Send 24-bit audio to a player that only accepts 24-bit (#9453) ([c1178fa](https://github.com/music-assistant/server/commit/c1178fa446fde96370b5a6bfb6d0fd85e5884e25))
- Keep an Endless Mix from one track going when its similar tracks were played recently (#9456) ([488a2fe](https://github.com/music-assistant/server/commit/488a2fed83c7a8b0bc06d5b41e333560afa96439))
- Keep the Spotify app's volume in step when you change one speaker of a group (#9433) ([f91370d](https://github.com/music-assistant/server/commit/f91370d0125ddc9e106345ef13950fe0a5593ecf))
- Avoid unnecessary lookups after a restart or when a music service was down (#9442) ([733fd16](https://github.com/music-assistant/server/commit/733fd16826866ca4ea69fbfa52a4a6863aa9ca2a))
- Fix Plexamp draining the phone battery while it controls a Plex Connect player (#9432) ([5f08559](https://github.com/music-assistant/server/commit/5f08559cdaf68949d10171dfdae16852da936d1e))
- Stop WLED Audio Sync repeating the last frame when frames stop coming (#9405) ([c97cca4](https://github.com/music-assistant/server/commit/c97cca4fb229f556ce28488ffa81fee17cb2da68))
- Declare get_playback_locks for the type checker (#9429) ([77611a7](https://github.com/music-assistant/server/commit/77611a72d897b81b1e0cf802592366dac31bd08a))
- Fix QQ Music recommendation rows failing once they are cached (#9404) ([d8e71ab](https://github.com/music-assistant/server/commit/d8e71ab252b06dcaa220f4e421a52836f618958e))
- Bring a Sonos Port back into its AirPlay group after a network outage (#9438) ([77269c5](https://github.com/music-assistant/server/commit/77269c5249adb47dc10331363031908c1afaade8))
- Show accented and non-Latin characters correctly on UPnP/DLNA players (#9427) ([e30a4bb](https://github.com/music-assistant/server/commit/e30a4bb3e45b54d5ca874f4d924cadea343860d8))
- Continue music after an announcement to a group that isn't playing (#9429) ([d2f37a3](https://github.com/music-assistant/server/commit/d2f37a393ab200bac74fa0232736f93d88ae0194))
- Start the repeat of a resumed track from its beginning on Sonos (#9132) ([2d28952](https://github.com/music-assistant/server/commit/2d28952a84957f6302776c3b6f47b4e892a858d8))
- Keep the position of a repeating track after a seek or resume (#9118) ([6191126](https://github.com/music-assistant/server/commit/6191126cb0653aaf672579da41b5e0272fbf98bf))
- Fix clearing a like on a track or radio station played from a URL (#9423) ([01f5d6e](https://github.com/music-assistant/server/commit/01f5d6e158ed81d3bf4c1f73a497950101f07164))
- Don't show an AirPlay Receiver as paused right after it starts (#9399) ([cddf689](https://github.com/music-assistant/server/commit/cddf68958457f37957936e86affe1a7dc6fae854))
- Fix HEOS failing on 2GB of continuous WAV data  (#9367) ([bbb8d86](https://github.com/music-assistant/server/commit/bbb8d861e1f629a310723fe5261f5da2f0ecafbf))
- Keep a skip when music is added to the queue right after it (#9394) ([78020f0](https://github.com/music-assistant/server/commit/78020f0b121fa467a389a7ee75b0533b714822dc))
- Keep AirPlay speakers in their group when they briefly drop off the network (#9393) ([4faaf1a](https://github.com/music-assistant/server/commit/4faaf1a1a3039e6c80fcc773a8b6bf843b048987))
- Sync the library of streaming services once a day instead of twice (#9346) ([9b36ef7](https://github.com/music-assistant/server/commit/9b36ef7c1015700f0bb5a820aa3cc38249cbe756))
- YouTube Music: pace every request of a library sync (#9392) ([1feadb2](https://github.com/music-assistant/server/commit/1feadb2554edc17d873ddad34c5cdbb64edf16fe))
- Skip an unchanged library sync again when the same item keeps failing (#9389) ([f4e17e7](https://github.com/music-assistant/server/commit/f4e17e7a179a32c1d8786126b319a73299e631f6))
- Show an external source when another app plays to a Sonos speaker (#9385) ([8159bce](https://github.com/music-assistant/server/commit/8159bcef07f398e59063415d746d7b0602b45d74))
- Skip the Tidal library sync when the collection did not change (#9354) ([79bcbff](https://github.com/music-assistant/server/commit/79bcbfffe6d7b689a1e9ab8c11148d31d549497b))
- Keep a Tidal track in the library after Tidal replaced its id (#9359) ([6e47057](https://github.com/music-assistant/server/commit/6e470574113d043d12600290e6a24bca6c1de909))
- Skip the Spotify library sync when the library did not change (#9356) ([96fd8af](https://github.com/music-assistant/server/commit/96fd8af4b29697172ee69edaa1a8699ac5677af5))
- Skip the Qobuz library sync when the favourites did not change (#9353) ([376ab5a](https://github.com/music-assistant/server/commit/376ab5a6deddac577ebb472e69ac5c1131b16097))
- Read only what is new from a Spotify library after a change (#9345) ([dfd5718](https://github.com/music-assistant/server/commit/dfd5718bb2eeb193a4c4b51c616e97b9d8ef6769))
- Let every music provider skip a library sync when nothing changed (#9343) ([d9c832c](https://github.com/music-assistant/server/commit/d9c832cb84e9d9d53b2773bfe401bd9c1e10ca6f))
- Send fewer requests to ARD Audiothek for podcast episodes (#9327) ([809e7c5](https://github.com/music-assistant/server/commit/809e7c5bf0d5e721c933ba60dab2d02894d2e5db))
- …and more, see the compare link

## 2.11.2.post202612271804

Built 2026-12-27 18:31 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/eb406243af76f94fb69c5bc358b8622c83223c3c) (eb406243a)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/09baf4af01b22e3621f1a899a78a5295ad225a7a) (09baf4af0)

### My changes

#### Frontend: 1 commit

- Give the mobile volume control a thick bar with step buttons ([7dbdef8](https://github.com/jrhubott/music-assistant-frontend/commit/7dbdef86ab1d6aa88caf94846e2dce6a0ee4c47f))

### Upstream changes

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.2

#### Frontend: 4 commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e17247ceba99...09baf4af01b2))

- Hide the "Known issues" button for community providers (#3818) ([9146b16](https://github.com/music-assistant/frontend/commit/9146b1655e7d9f081d808afbc1123100027e9cdb))
- Don't offer an admin players outside their player filter in the group controls (#3799) ([ba2d034](https://github.com/music-assistant/frontend/commit/ba2d0342b46043ee2a9bb149efe9431dbe1a9560))
- Make the title on detail pages selectable again (#3807) ([4c7f4d1](https://github.com/music-assistant/frontend/commit/4c7f4d1da6b2204d2e2403c9590ae1f29fe4f6d8))
- Fix locked group volume when the leading player has no volume control (#3776) ([e949992](https://github.com/music-assistant/frontend/commit/e949992cccbd58a4a9606f7c7585857bed4e086e))

## 2.11.2.post202612261649

Built 2026-12-26 17:10 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/eb406243af76f94fb69c5bc358b8622c83223c3c) (eb406243a)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/e17247ceba99e76cff423a60416e8d16dc905ae0) (e17247ceb)

### My changes

#### Server: 1 commit

- Stop telling clients that the install is unsupported ([bf2d6e8](https://github.com/jrhubott/music-assistant-server/commit/bf2d6e8518bf1c083022e6da81ea0323cbb93d63))

#### Frontend: 1 commit

- Name the account on Discover rows ([20089e7](https://github.com/jrhubott/music-assistant-frontend/commit/20089e70a8b96638d0c50ee4519d502f401dbb35))

### Upstream changes

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.2

None in this build.

## 2.11.2.post202612261622

Built 2026-12-26 16:49 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/eb406243af76f94fb69c5bc358b8622c83223c3c) (eb406243a)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/e17247ceba99e76cff423a60416e8d16dc905ae0) (e17247ceb)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.2

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/2853aeb019ac...eb406243af76))

- Stop telling clients that the install is unsupported ([bf2d6e8](https://github.com/jrhubott/music-assistant-server/commit/bf2d6e8518bf1c083022e6da81ea0323cbb93d63))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/f1a6badd30a1...e17247ceba99))

- Name the account on Discover rows ([20089e7](https://github.com/jrhubott/music-assistant-frontend/commit/20089e70a8b96638d0c50ee4519d502f401dbb35))

## 2.11.2.post202612242335

Built 2026-12-25 00:01 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/2853aeb019ac355a997c8d2c8511059de3754a1d) (2853aeb01)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/f1a6badd30a1bbbfc9dc68f9015b0f6baa7c7795) (f1a6badd3)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.2

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/24d94bce7a56...2853aeb019ac))

- Keep the reported crossfade when a player fetches a track in parts ([6a3749e](https://github.com/jrhubott/music-assistant-server/commit/6a3749ebcc4073ab5ad305d9717621c4e4711200))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/d3cfef5d4d22...f1a6badd30a1))

- Hide the unsupported installation banner ([3a16627](https://github.com/jrhubott/music-assistant-frontend/commit/3a16627a7995bf625ba895227601ae101f9ec6d0))

## 2.11.2.post202612241635

Built 2026-12-24 16:52 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/24d94bce7a56624fe3a876b1982f48679880b850) (24d94bce7)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/d3cfef5d4d228ecb0abf49984f20f64d4a87b26b) (d3cfef5d4)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.2

### Server: 58 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/cd192ce23e44...24d94bce7a56))

- Keep HEOS speakers playing over HEOS after a short connection loss (#9319) ([6691ebb](https://github.com/jrhubott/music-assistant-server/commit/6691ebbcabdc413fbf8d34ccc45007a7f5794fc2))
- Keep HEOS on Spotify after a stream disconnect (#9226) ([3398e36](https://github.com/jrhubott/music-assistant-server/commit/3398e36cae81a8db9f4430310dc1e23e329f8595))
- Use fewer Spotify requests for podcast episodes (#9289) ([e58221b](https://github.com/jrhubott/music-assistant-server/commit/e58221b95a5bbc4d3bddb36cd61ac36592460861))
- ⬆️ Update music-assistant-frontend to 2.17.405.post2 (#9312) ([6848d17](https://github.com/jrhubott/music-assistant-server/commit/6848d17c5b2c9a439e550284e2ac237d779829bd))
- Use fewer requests when finding a song on another service (#9258) ([a7fce3b](https://github.com/jrhubott/music-assistant-server/commit/a7fce3bba254d652f92049e713a8400bd9155ff2))
- Fix the favorite button for a radio song found by song recognition (#9306) ([9c5fc3e](https://github.com/jrhubott/music-assistant-server/commit/9c5fc3e593704f923082233a76aa8458ba6e22f0))
- Fix recommended music that would not play when each user has their own streaming account (#9307) ([70bfdf2](https://github.com/jrhubott/music-assistant-server/commit/70bfdf290dd041d283c2e38f643c6e5310357bf7))
- Keep playing past a run of unplayable tracks (#9259) ([ed378c0](https://github.com/jrhubott/music-assistant-server/commit/ed378c0f2aa6027b2681689cccb32d14bd858ab8))
- Fix a short audio gap after a Spotify Mix transition on Spotify Connect (#9251) ([164c45b](https://github.com/jrhubott/music-assistant-server/commit/164c45beb2d0dadd37c449b945e94bfb0b9f6175))
- Fix server hanging on shutdown when Plex Connect started a player twice (#9250) ([348b7a8](https://github.com/jrhubott/music-assistant-server/commit/348b7a846e2d50a8e4aab3bd2af5e3252a39378a))
- Start a track added to a cleared queue from its beginning (#9173) ([8fc0654](https://github.com/jrhubott/music-assistant-server/commit/8fc06546d7f3b416e861b373171bfe90843e3d91))
- Keep syncing Spotify playlists when the shared app is rate limited (#9182) ([0785267](https://github.com/jrhubott/music-assistant-server/commit/07852673399c9603cbac8eec0f994fd642105f7a))
- Find iHeartRadio songs that have a version in their title (#9265) ([694ad55](https://github.com/jrhubott/music-assistant-server/commit/694ad55a73aca83cd76dab3200daab800a637b73))
- Play the playlists of a MusicMe library account (#9183) ([9aae6fa](https://github.com/jrhubott/music-assistant-server/commit/9aae6fa7cb667971b7c1ee54aa42f58e841eaef1))
- Bump ya-passport-auth to 2.3.0 (fix Yandex login outside Russia) (#9191) ([fca5c78](https://github.com/jrhubott/music-assistant-server/commit/fca5c7829e54bab824d627822e192e94bb599df7))
- Fix Local files sync failing after a folder is moved or renamed (#9207) ([8af1ade](https://github.com/jrhubott/music-assistant-server/commit/8af1ade645d248c0f12b7c717a8db2443f801adc))
- Offer the tuner as the input a MusicCast zone switches to (#9189) ([5d2bb19](https://github.com/jrhubott/music-assistant-server/commit/5d2bb190c292b751f5fe9b83fe9c2ba6754b0759))
- Fix songs that could not be removed from a Spotify playlist (#9305) ([09d3f94](https://github.com/jrhubott/music-assistant-server/commit/09d3f9485d14ff1203b3515e8f976355b994c704))
- Fix Linn players showing as idle and stopping after one track over DLNA (#9286) ([9c65c19](https://github.com/jrhubott/music-assistant-server/commit/9c65c19d0165ee60f04a50c13ce75537b6a1fea1))
- Keep the next track playing when the speaker leading a group leaves (#9303) ([82cdaa7](https://github.com/jrhubott/music-assistant-server/commit/82cdaa7cb299b0082fc01c2e5a3b3f4f091e525f))
- Select an input like Line In on a sync group that isn't playing (#9294) ([edd7256](https://github.com/jrhubott/music-assistant-server/commit/edd72561646f407c162317883633038e4f423b28))
- Fix a WiiM going silent or pausing its group after a short network loss (#9293) ([b567759](https://github.com/jrhubott/music-assistant-server/commit/b56775966a447fa1ed5faa17347affc211c3be1a))
- Bring back greyed-out Local files tracks once their file is found again (#9298) ([5dca6b9](https://github.com/jrhubott/music-assistant-server/commit/5dca6b9276b8f428f1fba34113bf6d5758d616a4))
- Fix stuttering on lossless radio stations with a high bitrate (#9291) ([541f392](https://github.com/jrhubott/music-assistant-server/commit/541f392ba1be23a4fe559242d6e8b355e541e171))
- Fix WLED Audio Sync setup asking for the port with a slider (#9299) ([9943d21](https://github.com/jrhubott/music-assistant-server/commit/9943d21751d5179f1bdaad86216dd9d7c37d8de8))
- Fix players and queues getting stuck after a speaker loses its connection (#9275) ([6443162](https://github.com/jrhubott/music-assistant-server/commit/6443162de105135b39a8b49ce9633b7bd7e75776))
- Stop counting local files with ReplayGain tags as pending loudness analysis (#9253) ([1d6f6a4](https://github.com/jrhubott/music-assistant-server/commit/1d6f6a4e69e98f79461e1e58ccac762936c1e8e4))
- Keep both copies of an album in Local files when a file changes (#9252) ([5e7bdfd](https://github.com/jrhubott/music-assistant-server/commit/5e7bdfd73a288f77841149e10d5d79915cba237a))
- Mount a network share again when a Local files track can't be found (#9254) ([4f7ad60](https://github.com/jrhubott/music-assistant-server/commit/4f7ad609a8bd6f332444d6f2f21a7997fdb661ea))
- Fix playlists on SMB shares disappearing when adding a track (#9255) ([35afef8](https://github.com/jrhubott/music-assistant-server/commit/35afef86fd538dea3af4099f7cde6f9b1048c2e2))
- Return a sync group to its speaker's input after an announcement (#9287) ([71e82d3](https://github.com/jrhubott/music-assistant-server/commit/71e82d3cd53784ccd5acf18fcf117c5e7943ab0c))
- ⬆️ Update base image to 1.7.5 (#9200) ([bd58b19](https://github.com/jrhubott/music-assistant-server/commit/bd58b1964e6c6d2a9531eb85b0b04972a75424e6))
- Fix squeezelite players with a large audio buffer dropping out of their group (#9172) ([b9ca229](https://github.com/jrhubott/music-assistant-server/commit/b9ca229959e81e6762391a48c64bbcb08c35b083))
- Improve strict matching (#9256) ([584dada](https://github.com/jrhubott/music-assistant-server/commit/584dada70a45aafc68b221ec722bfa051ae6fac0))
- Fix gaps between tracks on DLNA players (#9177) ([10256a7](https://github.com/jrhubott/music-assistant-server/commit/10256a72f6141925d6bd25f284a05ca5d9a1a7a5))
- Alexa provider is deprecated. Switch to Alexa Devices from the Community Catalog (#9181) ([0456532](https://github.com/jrhubott/music-assistant-server/commit/04565323947be31acc890d8fd847767624e398a4))
- TeddyCloud: option to skip the check of the SSL certificate (#9187) ([c2f7f75](https://github.com/jrhubott/music-assistant-server/commit/c2f7f75600ae5b387cd3d66e5491f35842c6df98))
- Fix white noise on MPD players playing 24-bit uncompressed audio (#9222) ([1376e40](https://github.com/jrhubott/music-assistant-server/commit/1376e40e883f36583a5743bbb3cf592332b96743))
- Resume Spotify Connect after announcements (#9232) ([384f313](https://github.com/jrhubott/music-assistant-server/commit/384f3130ed06760b097230e56e83fd8febb0c8a0))
- Play a Home Assistant TTS message once instead of as a radio station (#9178) ([e2abe32](https://github.com/jrhubott/music-assistant-server/commit/e2abe3204845663080ab4346408bc342c81b921c))
- …and more, see the compare link

### Frontend: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/d9dec11b1e53...d3cfef5d4d22))

- Stop the Autoplay and Crossfade icon animations while playback is paused (#3732) ([cbe4b4c](https://github.com/jrhubott/music-assistant-frontend/commit/cbe4b4c6c28ac18ad44b804fcd03b07f3a54b75b))
- Update the setup wizard hints now that Spotify Connect and AirPlay Receiver ask for speakers (#3681) ([360d731](https://github.com/jrhubott/music-assistant-frontend/commit/360d73106f252433173527bc3a04f1e3a673f7fc))
- Stop logging a remote mode timeout after the service worker answered (#3674) ([7f5a2c9](https://github.com/jrhubott/music-assistant-frontend/commit/7f5a2c916644af12d4d4668627d9c5ea0ef6e976))
- Stop showing Reconnecting on a normal load from the Home Assistant sidebar (#3673) ([a786a9a](https://github.com/jrhubott/music-assistant-frontend/commit/a786a9a07ff5586b0f0685d5400674a619dd1842))
- Show the player a live source belongs to in Browse (#3700) ([9137d31](https://github.com/jrhubott/music-assistant-frontend/commit/9137d314b15f5c53c14e201b3616acaf0e8765a9))

## 2.11.1.post202612230253

Built 2026-12-23 03:20 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/cd192ce23e444d3f49468d4ba1ee822956060374) (cd192ce23)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/d9dec11b1e532270c22056c3fff8de4a563a3610) (d9dec11b1)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/a79ab8b25b77...cd192ce23e44))

- Leave AI Radio as it is upstream ([250f18a](https://github.com/jrhubott/music-assistant-server/commit/250f18ae69df09bc4f2d1d9b97ee961f3741e511))
- Play a spoken break once when the player asks for it early ([ed6a398](https://github.com/jrhubott/music-assistant-server/commit/ed6a3989b0a2944d2a9367f15df97a833b46e70f))

### Frontend: 0 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/4acff8aea409...d9dec11b1e53))


## 2.11.1.post202612230023

Built 2026-12-23 00:41 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/a79ab8b25b7772c4a5f7c8c703074bd7985c7698) (a79ab8b25)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/4acff8aea409b48c26ddc8a9b4d785d4a74524f1) (4acff8aea)

The plugins are no longer built in. The app installs each one that is set up from the Marketplace
by itself when it starts, and keeps its settings. That needs a connection to the internet.

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: no new commits

### Frontend: no new commits

## 2.11.1.post202612222350

Built 2026-12-23 00:15 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/a79ab8b25b7772c4a5f7c8c703074bd7985c7698) (a79ab8b25)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/4acff8aea409b48c26ddc8a9b4d785d4a74524f1) (4acff8aea)
- plugins [`v0.4.0`](https://github.com/jrhubott/music-assistant-plugins/tree/565a786937c84aeaae151622e883ab130ca6619b) (565a78693)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 0 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/69f86bbc6b3e...a79ab8b25b77))


### Frontend: 0 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/acf15e2f0a2f...4acff8aea409))


### Plugins: no new commits

## 2.11.1.post202612222321

Built 2026-12-22 23:50 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/69f86bbc6b3e2326e898c4a9422fb6e339d93b00) (69f86bbc6)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)
- plugins [`v0.4.0`](https://github.com/jrhubott/music-assistant-plugins/tree/565a786937c84aeaae151622e883ab130ca6619b) (565a78693)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: no new commits

### Frontend: no new commits

### Plugins: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/d0ec03618057...565a786937c8))

- Add House Party (#2) ([565a786](https://github.com/jrhubott/music-assistant-plugins/commit/565a786937c84aeaae151622e883ab130ca6619b))

## 2.11.1.post202612222205

Built 2026-12-22 22:29 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/69f86bbc6b3e2326e898c4a9422fb6e339d93b00) (69f86bbc6)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)
- plugins [`v0.3.0`](https://github.com/jrhubott/music-assistant-plugins/tree/d0ec03618057a7d0669e599318a7204c4c2acf3a) (d0ec03618)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: no new commits

### Frontend: no new commits

### Plugins: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/40f01f2ed593...d0ec03618057))

- Publish the song and the light show to MQTT ([d0ec036](https://github.com/jrhubott/music-assistant-plugins/commit/d0ec03618057a7d0669e599318a7204c4c2acf3a))
- Share the music with consoles and Home Assistant ([1e41a5a](https://github.com/jrhubott/music-assistant-plugins/commit/1e41a5a7f7871515500586aa57cee8d4d391dbd2))

## 2.11.1.post202612222145

Built 2026-12-22 22:05 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/69f86bbc6b3e2326e898c4a9422fb6e339d93b00) (69f86bbc6)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)
- plugins [`v0.2.0`](https://github.com/jrhubott/music-assistant-plugins/tree/40f01f2ed593be7174240967945668d7b2ca5e35) (40f01f2ed)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/9e24ba1d3039...69f86bbc6b3e))

- Move the ElevenLabs provider to its own repository ([804138d](https://github.com/jrhubott/music-assistant-server/commit/804138dbdd38eb96e01777fe9b9acda66035d81a))

### Frontend: no new commits

### Plugins: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/044f6f937ec8...40f01f2ed593))

- Install every plugin into the server images ([40f01f2](https://github.com/jrhubott/music-assistant-plugins/commit/40f01f2ed593be7174240967945668d7b2ca5e35))
- Read E1.31 packets while sending them in the sequence test ([29ac70c](https://github.com/jrhubott/music-assistant-plugins/commit/29ac70c5d770ff188e11d424df8ffd1979861c80))
- Hold several plugins and add ElevenLabs text-to-speech ([3f53e46](https://github.com/jrhubott/music-assistant-plugins/commit/3f53e4698eb16feb187f1106f5b8c98169a12c35))

## 2.11.1.post202612222124

Built 2026-12-22 21:44 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/69f86bbc6b3e2326e898c4a9422fb6e339d93b00) (69f86bbc6)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)
- plugins [`v0.2.0`](https://github.com/jrhubott/music-assistant-plugins/tree/40f01f2ed593be7174240967945668d7b2ca5e35) (40f01f2ed)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/9e24ba1d3039...69f86bbc6b3e))

- Move the ElevenLabs provider to its own repository ([804138d](https://github.com/jrhubott/music-assistant-server/commit/804138dbdd38eb96e01777fe9b9acda66035d81a))

### Frontend: no new commits

### Plugins: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/044f6f937ec8...40f01f2ed593))

- Install every plugin into the server images ([40f01f2](https://github.com/jrhubott/music-assistant-plugins/commit/40f01f2ed593be7174240967945668d7b2ca5e35))
- Read E1.31 packets while sending them in the sequence test ([29ac70c](https://github.com/jrhubott/music-assistant-plugins/commit/29ac70c5d770ff188e11d424df8ffd1979861c80))
- Hold several plugins and add ElevenLabs text-to-speech ([3f53e46](https://github.com/jrhubott/music-assistant-plugins/commit/3f53e4698eb16feb187f1106f5b8c98169a12c35))

## 2.11.1.post202612222030

Built 2026-12-22 20:47 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/9e24ba1d30395c02ecd31c9ea6ecdc16776a18ca) (9e24ba1d3)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)
- Light Controller plugin [`v0.1.0`](https://github.com/jrhubott/light-controller/tree/044f6f937ec83d0a29c0cb1572a63a4816b109b0) (044f6f937)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: no new commits

### Frontend: no new commits

## 2.11.1.post202612220751

Built 2026-12-22 08:14 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/9e24ba1d30395c02ecd31c9ea6ecdc16776a18ca) (9e24ba1d3)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/1a58b7e8f970...9e24ba1d3039))

- Name the Apple Music user as the owner of their own playlists ([599196b](https://github.com/jrhubott/music-assistant-server/commit/599196b5c5edb38e99e48571a73e799e38038582))
- ElevenLabs: default to Eleven v4 and leave out the settings it lacks ([4902045](https://github.com/jrhubott/music-assistant-server/commit/4902045baf679be3556fd43c12f71d6f17f73799))

### Frontend: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e6ea85da3aaa...acf15e2f0a2f))

- Party: show reactions as images instead of text emojis ([3ea4af2](https://github.com/jrhubott/music-assistant-frontend/commit/3ea4af22d7fae1c02f5994f22aa371f8298d126f))
- Name the account in provider icon tooltips ([fa62d1a](https://github.com/jrhubott/music-assistant-frontend/commit/fa62d1a263cdd4ade883e5416e6f30093e24bcac))
- Party: keep the screen updating after a server restart ([d70d156](https://github.com/jrhubott/music-assistant-frontend/commit/d70d156f0e9ef9b58dfd8e666ceee46381844f0c))

## 2.11.1.post202612220730

Built 2026-12-22 07:50 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/9e24ba1d30395c02ecd31c9ea6ecdc16776a18ca) (9e24ba1d3)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/acf15e2f0a2f5fbee9d38daa2eda5ade9533667e) (acf15e2f0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/1a58b7e8f970...9e24ba1d3039))

- Name the Apple Music user as the owner of their own playlists ([599196b](https://github.com/jrhubott/music-assistant-server/commit/599196b5c5edb38e99e48571a73e799e38038582))
- ElevenLabs: default to Eleven v4 and leave out the settings it lacks ([4902045](https://github.com/jrhubott/music-assistant-server/commit/4902045baf679be3556fd43c12f71d6f17f73799))

### Frontend: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e6ea85da3aaa...acf15e2f0a2f))

- Party: show reactions as images instead of text emojis ([3ea4af2](https://github.com/jrhubott/music-assistant-frontend/commit/3ea4af22d7fae1c02f5994f22aa371f8298d126f))
- Name the account in provider icon tooltips ([fa62d1a](https://github.com/jrhubott/music-assistant-frontend/commit/fa62d1a263cdd4ade883e5416e6f30093e24bcac))
- Party: keep the screen updating after a server restart ([d70d156](https://github.com/jrhubott/music-assistant-frontend/commit/d70d156f0e9ef9b58dfd8e666ceee46381844f0c))

## 2.11.1.post202612220457

Built 2026-12-22 05:14 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/1a58b7e8f970fd866d9c499f0b02486ae3257d1b) (1a58b7e8f)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/e6ea85da3aaaafdcdb85383e732e47ef6d30ec96) (e6ea85da3)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/03885cf9dd1f...1a58b7e8f970))

- Use the album colors in Hue Awesome mode ([ab6a5f8](https://github.com/jrhubott/music-assistant-server/commit/ab6a5f831b6aa1ccd91633582751ebdb8603cb42))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/3abf230ed707...e6ea85da3aaa))

- Disable settings whose dependency is itself disabled ([bd97fa2](https://github.com/jrhubott/music-assistant-frontend/commit/bd97fa2f6bbd83a995c924938f620c793d7132f8))

## 2.11.1.post202612220426

Built 2026-12-22 04:49 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/03885cf9dd1f19b1eff70b4b3da5e8b7386b5521) (03885cf9d)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/3abf230ed70798747b249dcd65c183885c70042f) (3abf230ed)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/4d805fa1724e...03885cf9dd1f))

- AI Radio: try out hosts, adjustable voice fades, party requests and delivery cues ([26632ee](https://github.com/jrhubott/music-assistant-server/commit/26632eeb8e138f950cd9c7d972d86547e60c1d9d))
- ElevenLabs: add voice style settings and delivery cues ([9d22be9](https://github.com/jrhubott/music-assistant-server/commit/9d22be94c858f48bd0a3328502f1a495bfca8de5))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/3690ffd164a0...3abf230ed707))

- AI Radio: try out a host or segment on the selected player ([e5190e2](https://github.com/jrhubott/music-assistant-frontend/commit/e5190e2c7ac0094949329bc9f9a3ede73b3b050f))

## 2.11.1.post202612220325

Built 2026-12-22 03:41 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/4d805fa1724e6b515a4bd844c4392235e17ba914) (4d805fa17)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/3690ffd164a00eb3dc2ec08d33a453227a079d5f) (3690ffd16)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/96c521246484...4d805fa1724e))

- Add ElevenLabs text-to-speech provider ([6db55d5](https://github.com/jrhubott/music-assistant-server/commit/6db55d5e1bd7b6761d07182b5d7671f45ec40309))

### Frontend: no new commits

## 2.11.1.post202612220239

Built 2026-12-22 03:05 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/96c521246484e42fd0b2d7eb10cc2562aa6f4428) (96c521246)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/3690ffd164a00eb3dc2ec08d33a453227a079d5f) (3690ffd16)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/000d5f6e76f4...96c521246484))

- Let Awesome mode follow the style of each song ([983fac9](https://github.com/jrhubott/music-assistant-server/commit/983fac9d5c4cfd68d2794aa9105be508d60c3b52))
- Add color discipline and song handoff to Hue Party Auto ([b7fb4dc](https://github.com/jrhubott/music-assistant-server/commit/b7fb4dc0dd430de72e0d55b5035ddaca5948ea8b))
- Add a song-aware light show to Hue Party Auto ([2da7279](https://github.com/jrhubott/music-assistant-server/commit/2da7279c1bf84f33c69c30b9edd1c0decd86616d))

### Frontend: no new commits

## 2.11.1.post202612220059

Built 2026-12-22 01:20 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/000d5f6e76f4531eebee758b1248088011fe46dc) (000d5f6e7)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/3690ffd164a00eb3dc2ec08d33a453227a079d5f) (3690ffd16)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/e0577e04a045...000d5f6e76f4))

- AI Radio: blend the host with the songs like a radio DJ ([734eb68](https://github.com/jrhubott/music-assistant-server/commit/734eb68c2c34e5e1e88596eb69e76c87647774e4))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/41e9b84e8ef3...3690ffd164a0))

- Party: reload the screen after a server update and swap the party name ([ecc73ff](https://github.com/jrhubott/music-assistant-frontend/commit/ecc73ff02267ff8e0fd40faf13fb952a96a2a167))

## 2.11.1.post202612212330

Built 2026-12-21 23:53 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/e0577e04a045c53c9d43de67049494ffea0022fa) (e0577e04a)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/41e9b84e8ef3c832a83ce06db1ddd5e1c65fbf41) (41e9b84e8)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/a77a2233c5d5...e0577e04a045))

- Let party guests use reactions, host mode and guest tokens again ([825241c](https://github.com/jrhubott/music-assistant-server/commit/825241cdc694dc765aa78b041c477b00a3da425e))
- Party: add guest Wi-Fi settings for a QR code on the party screen ([e7d34f2](https://github.com/jrhubott/music-assistant-server/commit/e7d34f24aa5c19091bac15c33e9800884ed892ae))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/cd341299a5ac...41e9b84e8ef3))

- Party: show a guest Wi-Fi QR code on the party screen ([d3b4a5a](https://github.com/jrhubott/music-assistant-frontend/commit/d3b4a5a9182e28ab1e62ea92a14d81ff5e89946c))

## 2.11.1.post202612201901

Built 2026-12-20 19:26 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/a77a2233c5d54561fb9a26def759b5e8918da7db) (a77a2233c)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/cd341299a5ac78fd5dd2985a3e6d26e332ef9652) (cd341299a)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.11.1

### Server: at least 243 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/067d5cbf36b7...a77a2233c5d5))

- ⬆️ Update music-assistant-frontend to 2.17.405.post1 (#9160) ([a94178f](https://github.com/jrhubott/music-assistant-server/commit/a94178f4a6bf5df58244fea618fc6e459e044150))
- Clear the Sendspin cover when the next image can't be decoded (#9035) ([cbd6b67](https://github.com/jrhubott/music-assistant-server/commit/cbd6b67f73b298b7bcf934713476df28a8d1bde0))
- Keep the MusicBrainz linking tests off the network (#9158) ([a85ed1d](https://github.com/jrhubott/music-assistant-server/commit/a85ed1d046d6bf0bc9313ab9db84f87fb88ce122))
- Play ambient sounds endlessly instead of repeating a 30 second clip (#9144) ([20445b7](https://github.com/jrhubott/music-assistant-server/commit/20445b7b42dd86db88ee00b8d8f0fa176ab6c512))
- Fix radio stopping after about 10 minutes on Fully Kiosk (#9150) ([229ef89](https://github.com/jrhubott/music-assistant-server/commit/229ef8949056b88148db8094919e9f75a7812ec4))
- Stop listing screen-only Sendspin devices as audio outputs (#9148) ([1eab4ab](https://github.com/jrhubott/music-assistant-server/commit/1eab4ab5de067e8fbaa40659138a217185f007e3))
- Keep playback responsive while scanning large local music libraries (#9152) ([c32eadd](https://github.com/jrhubott/music-assistant-server/commit/c32eadd08500854a7ac5136c6db521f34df6e326))
- TeddyCloud: sign in when the web login is turned on (#9069) ([b2fc082](https://github.com/jrhubott/music-assistant-server/commit/b2fc0823b64595245644b7d157f24f4b1806fc0a))
- Migrate SiriusXM favorites saved before the aiosxm swap (#9096) ([655567f](https://github.com/jrhubott/music-assistant-server/commit/655567fee26b5154a0cccfbec2e9a3164f1fc7e1))
- Fix MusicMe sign-in (#9145) ([f9dd9f4](https://github.com/jrhubott/music-assistant-server/commit/f9dd9f4b23787713d23cf91c79c1bb3e0e95b3e1))
- Let the Pocket Casts Up Next and other special folders be played from the UI (#9149) ([616a8a1](https://github.com/jrhubott/music-assistant-server/commit/616a8a124283d7b2478a53a57cb7986a440d33d0))
- Fix Music Quiz games that can't start with music not shared with guests (#9143) ([24e5a82](https://github.com/jrhubott/music-assistant-server/commit/24e5a82f1007f42196dd72e37fb1317dc971920f))
- Fix beeps at track changes on Sonos S1 speakers (#9115) ([44d7d7a](https://github.com/jrhubott/music-assistant-server/commit/44d7d7a2697d2f74c7587e5aa2fa0bc6780bb4bc))
- Fix dropouts on HLS radio stations that deliver their audio slowly (#9138) ([c3775fd](https://github.com/jrhubott/music-assistant-server/commit/c3775fd2ee27e86e74ecf649462ab5cde53491b6))
- Fix slow album pages for users with many favorites (#9139) ([bbc4c5b](https://github.com/jrhubott/music-assistant-server/commit/bbc4c5b7d6d54d3ef76d406cbb16058738a2c8cc))
- Fix DLNA players refusing to play uncompressed audio (#9135) ([1af182e](https://github.com/jrhubott/music-assistant-server/commit/1af182e1b93148db5147a5ee2bf290e90136bb27))
- Treat station logos Pillow can't decode as missing artwork (#9137) ([c20eb3a](https://github.com/jrhubott/music-assistant-server/commit/c20eb3ab0f561a15372e79c9d80ce6cf68774bdb))
- Fix static on Squeezelite players playing uncompressed audio (#9089) ([842d005](https://github.com/jrhubott/music-assistant-server/commit/842d005f65608a55f71a77013eccf66f598c01d5))
- Raumfeld: absorb a room's renderer that returned under a new id (#9085) ([048d630](https://github.com/jrhubott/music-assistant-server/commit/048d63011e7a2e1ae49446eb05f9df58b577a6ca))
- Update the Spotify Soloist engine right away when it is still on version 1 (#9134) ([5483576](https://github.com/jrhubott/music-assistant-server/commit/548357615def82d9ec2307671c988aa0b813e263))
- Fix iHeartRadio station title showing the raw now playing cart (#9092) ([0122594](https://github.com/jrhubott/music-assistant-server/commit/01225941f679cdeb6f198a6eedebf42a48be5a70))
- Fix Plex login for an owned server that plex.tv lists as a sync device (#9128) ([4c71dda](https://github.com/jrhubott/music-assistant-server/commit/4c71ddadd2f47948a5ea4ddf25cb5dc40ca62100))
- Fix tracks playing twice on some DLNA renderers (#9113) ([7adddfe](https://github.com/jrhubott/music-assistant-server/commit/7adddfe552c485b920b282ea7e980be2bf1e4d2a))
- Fix repeat and tracks without artwork when controlling from a Snapcast client (#9121) ([3200d47](https://github.com/jrhubott/music-assistant-server/commit/3200d47480ca8aae46bc347ad2f1e5450af2a5e9))
- Ask which players to use when adding Spotify Connect or AirPlay Receiver (#9117) ([5715c12](https://github.com/jrhubott/music-assistant-server/commit/5715c1220d7b050aaf2027bfc9b1dea1379534e2))
- Fix AI Radio clips restarting on grouped Sonos speakers (#9116) ([96a4171](https://github.com/jrhubott/music-assistant-server/commit/96a4171bfec08d930e47582f0bf4d5413bc57935))
- Fix Bluesound players not playing with the default playback quality (#9112) ([858b46a](https://github.com/jrhubott/music-assistant-server/commit/858b46a96c54d7db64f0ccc128f8208f0e4455f5))
- Fix playing to a group with an Arylic or other older LinkPlay speaker (#9110) ([db405c9](https://github.com/jrhubott/music-assistant-server/commit/db405c941756865ca2242ec9a16ec3ed69ee4516))
- Ask to pair Spotify again when Spotify refused the stored login (#9107) ([87e76c7](https://github.com/jrhubott/music-assistant-server/commit/87e76c7231e3451c925391baf310b7b7d80bb77c))
- Start AirPlay on an Edifier at its own volume instead of its last AirPlay level (#9072) ([7ff20f5](https://github.com/jrhubott/music-assistant-server/commit/7ff20f5f3256adfe37314b18b58ef21a87a0aee4))
- Fix HomePods stuck on playing after an iPhone stops AirPlaying to them (#9097) ([5e035c8](https://github.com/jrhubott/music-assistant-server/commit/5e035c801e73b85d7fc059672f3eba3913664c79))
- Show the Spotify Connect engines in the diagnostics report (#9102) ([2d02fcb](https://github.com/jrhubott/music-assistant-server/commit/2d02fcb65bc1ebd6f9de12897e6a792b8dcfb0dd))
- Keep live and other versions apart when merging tracks of one recording (#9084) ([256c74d](https://github.com/jrhubott/music-assistant-server/commit/256c74d3181853a03dbbb8afb0510a89e5818cc2))
- Log why a Spotify track gave no audio (#9101) ([a66c19d](https://github.com/jrhubott/music-assistant-server/commit/a66c19d60f70917ed3240cc179f23afda10ead8c))
- Fix Sonos speakers dropping out of a group with Sendspin or AirPlay speakers (#9106) ([4ed0a15](https://github.com/jrhubott/music-assistant-server/commit/4ed0a151a114ef1a6cb6f7d936b5354b082f8a00))
- Stop AcoustID from giving live and acoustic files the studio recording (#9098) ([c9e3657](https://github.com/jrhubott/music-assistant-server/commit/c9e3657ccd18cd91e6b92b945dc9cca4f3be5d2b))
- Let speakers that reconnect quickly rejoin a playing sync group (#9070) ([c1cf7f4](https://github.com/jrhubott/music-assistant-server/commit/c1cf7f495b5d53faef3865699ef7e77b17e01ff4))
- Restore the player volume after an announcement when the Spotify Connect session has ended (#9068) ([f315e86](https://github.com/jrhubott/music-assistant-server/commit/f315e864c9ac92f6a4f3bdc28df425b41ec46576))
- Resume multipart audiobooks faster (#9062) ([c2b0260](https://github.com/jrhubott/music-assistant-server/commit/c2b02600025241847dba0543f64398a9eff37ba7))
- Clean up community providers that are now built into Music Assistant (#9060) ([bf6f186](https://github.com/jrhubott/music-assistant-server/commit/bf6f1866441853703bb0c665693e57a3017c7e03))
- …and more, see the compare link

### Frontend: at least 242 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/440b64bc0a1d...cd341299a5ac))

- Add a queue-all button to the artist Top tracks row ([2478e3d](https://github.com/jrhubott/music-assistant-frontend/commit/2478e3dcc38b0d298d17e95d8a55e759d5b1f2ad))
- Show every editable playlist in the Add to playlist dialog (#3684) ([ba3cff1](https://github.com/jrhubott/music-assistant-frontend/commit/ba3cff138e106b808efd6b3c6a2136cf59d9e288))
- Lokalise translations update (#3664) ([b3ca2b6](https://github.com/jrhubott/music-assistant-frontend/commit/b3ca2b67393cf419205a3870de8d83d30f4f372d))
- Redesign the Music Quiz TV dashboard (#3654) ([a55b2b1](https://github.com/jrhubott/music-assistant-frontend/commit/a55b2b1b7755bb9f9606fa44790a198895431c54))
- Hide the statistics row on Discover until there is a play (#3660) ([cf09dbb](https://github.com/jrhubott/music-assistant-frontend/commit/cf09dbbbbfb714c5edb0e9fc53c0e56528ec07cc))
- Remember the chosen tab of the statistics top items (#3659) ([fc7b535](https://github.com/jrhubott/music-assistant-frontend/commit/fc7b535f36908b8c1781b41c911c7d48bd5e156e))
- Keep your settings when Music Assistant is open in more than one tab (#3658) ([29de938](https://github.com/jrhubott/music-assistant-frontend/commit/29de9383ba7a105b7f5fe1de46dcdd49382bbbbb))
- Show discography releases your music services have in colour (#3628) ([f7bdea0](https://github.com/jrhubott/music-assistant-frontend/commit/f7bdea09eafeb2c0e034ddc06a2ddbb580900146))
- Keep lights, screens and controllers out of the player list (#3657) ([ba0f9c7](https://github.com/jrhubott/music-assistant-frontend/commit/ba0f9c78f9ed62d73aed7a52ab76ff9cf32e13c2))
- Keep the now-playing equalizer still when reduced motion is on (#3655) ([070feaa](https://github.com/jrhubott/music-assistant-frontend/commit/070feaa9140d2e960f65e2014e2d1019240bf8c7))
- Show the ghost-outline button's outline at full strength (#3656) ([7a60023](https://github.com/jrhubott/music-assistant-frontend/commit/7a60023974d1684072d63e38cb50de5b8efc560e))
- Make the move or join offer stand out and close it for now only (#3650) ([17c0df3](https://github.com/jrhubott/music-assistant-frontend/commit/17c0df3b0a0427bc52871cb74b4d5b19d7a277a8))
- Show the Title Reveal round on the Music Quiz TV dashboard (#3653) ([3509581](https://github.com/jrhubott/music-assistant-frontend/commit/35095811bb6d3dda0e33e5caec579ba0ba4fd588))
- Add a podcast by its URL from the Podcasts page (#3652) ([2dfbab7](https://github.com/jrhubott/music-assistant-frontend/commit/2dfbab7f815e1733bbb41bb28d3e3cd8480c2825))
- Give the Music Quiz leaderboard more room when playing along (#3651) ([e77d358](https://github.com/jrhubott/music-assistant-frontend/commit/e77d35886be957afcfe7674a195b7ef55fb1629e))
- Stop the Music Quiz setup summary values competing with the Change buttons (#3649) ([4c1a23e](https://github.com/jrhubott/music-assistant-frontend/commit/4c1a23ed56763be31a9fb5bc04fb79cbd89934fe))
- Remove the rank numbers from an artist's top tracks (#3648) ([ce7d79d](https://github.com/jrhubott/music-assistant-frontend/commit/ce7d79de35affbdc16910c9acb7e58a9a013c5ef))
- Show the queue's sources as a compact header row instead of pills (#3640) ([37ab471](https://github.com/jrhubott/music-assistant-frontend/commit/37ab47175f4ecfd55e893be00aa336477db14373))
- Add a noteworthy-change label for the release blog post (#3646) ([222f20d](https://github.com/jrhubott/music-assistant-frontend/commit/222f20ddaad1b17e96e4bd52a04b46bfb779f6a2))
- Open the buffered queue item info on tap (#3645) ([b4e6842](https://github.com/jrhubott/music-assistant-frontend/commit/b4e6842edd7f14b8a7d65d5e00518ee2e82b60b6))
- Reload an outdated tab when a page no longer loads after an update (#3610) ([988ea14](https://github.com/jrhubott/music-assistant-frontend/commit/988ea1467e282b0b670f53fc032ff95a3f526bc2))
- Keep toasts above the player bar on desktop (#3641) ([527058a](https://github.com/jrhubott/music-assistant-frontend/commit/527058a8c598e13b024d41e89f1c6a8a5890a3b5))
- Use one rule for who can join a player's group (#3639) ([d547d4a](https://github.com/jrhubott/music-assistant-frontend/commit/d547d4a21e65f46a983621de1b3212561f79b037))
- Show what's new in the Marketplace details of a community provider (#3638) ([53f8163](https://github.com/jrhubott/music-assistant-frontend/commit/53f816385034561642abf4cc87c241431b51e962))
- Show the track version in the queue (#3635) ([215a6cc](https://github.com/jrhubott/music-assistant-frontend/commit/215a6cc38949a4b8bce828c11d195572aa407bb9))
- Move music to another player straight from the player list (#3637) ([f92493f](https://github.com/jrhubott/music-assistant-frontend/commit/f92493f48629f907d44f74e40d64e4085f8d4492))
- Offer to move or join the music playing on another player (#3636) ([c5378ae](https://github.com/jrhubott/music-assistant-frontend/commit/c5378aeacd52772d10e0c07fac03ba8ddba0f601))
- Hide grouped players by default (#3634) ([a592446](https://github.com/jrhubott/music-assistant-frontend/commit/a59244639d961029cac40fb11b827be89b98dd26))
- Show what's new in a community provider update (#3633) ([61dc946](https://github.com/jrhubott/music-assistant-frontend/commit/61dc9463026395b6e4ebb3855dc3e9c8c653bd53))
- Show the player name when nothing is playing (#3632) ([9240ba1](https://github.com/jrhubott/music-assistant-frontend/commit/9240ba176a83720ecfb6e4341c0adcb3c430bf0e))
- Show grouped players in the player list (#3626) ([f6794be](https://github.com/jrhubott/music-assistant-frontend/commit/f6794be81ebcd988c8c0f25b5210f4615f457221))
- Refresh the podcast episode list on the refresh button (#3629) ([ef070ea](https://github.com/jrhubott/music-assistant-frontend/commit/ef070ea1dcdc433ad9a4f6fc58be0ff6be3ac97c))
- Lokalise translations update (#3631) ([16cc89a](https://github.com/jrhubott/music-assistant-frontend/commit/16cc89a8774d0c2136ed1267be4f73ebcad09c08))
- Clearer and corrected settings texts (#3630) ([0d75521](https://github.com/jrhubott/music-assistant-frontend/commit/0d7552156243e5f3b6e06b3f40ac847c2acab699))
- Skip the song a thumbs down dislikes ([62deaf8](https://github.com/jrhubott/music-assistant-frontend/commit/62deaf8f105fc96af5635645f80fbb4dd897d044))
- Make the thumbs the default rating controls ([f190045](https://github.com/jrhubott/music-assistant-frontend/commit/f1900455b98b895ee2383e241994838bd680c961))
- Hidden players are no longer offered in the group controls (#3627) ([13e59d7](https://github.com/jrhubott/music-assistant-frontend/commit/13e59d76c4b7bcc1073f9e7fd281cef29863736d))
- Show the signed-in user's favorite state of the playing item ([5b18fa3](https://github.com/jrhubott/music-assistant-frontend/commit/5b18fa35e3fb38284b25ce025ac5e8556a5d82b4))
- Add an optional thumbs up and down to the players ([88344c4](https://github.com/jrhubott/music-assistant-frontend/commit/88344c46f4b0c7ea381d55247475dcb7869b87a8))
- Keep queue toasts usable over the search dialog ([2efb3ac](https://github.com/jrhubott/music-assistant-frontend/commit/2efb3ac9bb315c1720b1e9b74b3357570f083757))
- …and more, see the compare link

## 2.10.16.post202612122330

Built 2026-12-12 23:47 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/067d5cbf36b7c9da3841f8afe80b2fb8e9d04715) (067d5cbf3)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/440b64bc0a1d8d0e512d270747d25187840499f2) (440b64bc0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.16

### Server: at least 242 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/ef3b682ca5cc...067d5cbf36b7))

- Use the patched meteorjson fork in place of orjson (#8883) ([6a73044](https://github.com/jrhubott/music-assistant-server/commit/6a730449f3b740f506fd8577c326f92f4dddcf1c))
- Back off when refreshing the SoundCloud access token fails (#8434) ([34a324d](https://github.com/jrhubott/music-assistant-server/commit/34a324d2bd8b4d3c27b7998d4d42d665074bf957))
- Give each self-titled album its own folder in Local files (#8294) ([70d973d](https://github.com/jrhubott/music-assistant-server/commit/70d973d7de555390a0a7940bc868f5c07639e966))
- Keep a WiiM seek from jumping ahead by the previous stream's position (#7271) ([d4ca350](https://github.com/jrhubott/music-assistant-server/commit/d4ca3503e9de00e6d83e167d5a020142eee3ee7b))
- Keep SoundCloud signed in by refreshing its access token (#7343) ([df4179e](https://github.com/jrhubott/music-assistant-server/commit/df4179edd28b0017dbf15e995d784db569300dcf))
- Turn Smart Fades off on systems below its recommended hardware (#8369) ([24da26f](https://github.com/jrhubott/music-assistant-server/commit/24da26f97da3eb9f54afae4d107a7be1fa2cc4da))
- Only auto-enable Smart Fades on recommended hardware (#6605) ([71e2e61](https://github.com/jrhubott/music-assistant-server/commit/71e2e619e437453c6b50f1640dca42c3edfacc9a))
- Fix WebDAV setup failing for a share served at the server root (#8295) ([c7d3dd4](https://github.com/jrhubott/music-assistant-server/commit/c7d3dd4f88f70d6ab8137b6b7a33bd35db2d327f))
- Keep WiiM and Bose SoundTouch speakers at their own volume when AirPlay starts (#8176) ([a7af18f](https://github.com/jrhubott/music-assistant-server/commit/a7af18f396439d2557a64c4d192b06c8ea56e6d7))
- Deezer: fix audiobooks stopping after the first chapter (#8054) ([abf2e29](https://github.com/jrhubott/music-assistant-server/commit/abf2e294109762d2ef954db7815b5ac5e1c57e85))
- Check a radio station again after its address could not be reached (#8100) ([af3e64c](https://github.com/jrhubott/music-assistant-server/commit/af3e64cd3275f173f32c05402d026e060a72e209))
- Stop a WiiM on squeezelite from pausing what plays right after a stop (#7968) ([d423c08](https://github.com/jrhubott/music-assistant-server/commit/d423c08c7ec4e91423ea4ac9fabb3313ba0ed8cd))
- Keep the control connection to HomePods and Apple TVs open (#8145) ([4863556](https://github.com/jrhubott/music-assistant-server/commit/4863556623a511548adf88603fa950472ec1c6e8))
- Don't create dashboard displays for Chromecast Audio and Home Mini speakers (#7997) ([c10303e](https://github.com/jrhubott/music-assistant-server/commit/c10303e4bb846f9c1a9c3074922cfe64f4e5714d))
- Fix Spotify Connect staying silent when playback starts outside the Spotify app (#8129) ([136ad5b](https://github.com/jrhubott/music-assistant-server/commit/136ad5b68181ff9717120343bb58bc316e883f97))
- Fix Spotify Connect hanging after a stop with go-librespot (#8127) ([034b653](https://github.com/jrhubott/music-assistant-server/commit/034b6531c75c749c78c926e0dd8db38e41406088))
- Keep syncing YouTube Music tracks when an upload can't be resolved (#8130) ([80def9d](https://github.com/jrhubott/music-assistant-server/commit/80def9d66bbcfba8224809b9ad7b32d01e43a681))
- Update airplay-cli to v0.5.19 (#8200) ([bc2a792](https://github.com/jrhubott/music-assistant-server/commit/bc2a792b8096881dc1656d2facc93488a993e384))
- Bump `aiosendspin` to 11.0.0 to fix silent line-in from idle Sendspin devices (#8184) ([9acd461](https://github.com/jrhubott/music-assistant-server/commit/9acd4618b1c24ee6e97e07cd1f82fda9af0ce5fe))
- Play podcast episodes from Spotify playlists instead of failing on them as tracks (#8188) ([5e82cba](https://github.com/jrhubott/music-assistant-server/commit/5e82cbad7e86dc4441691a71565405c62fe33ea7))
- Sync Audible audiobooks that have no cover image (#7993) ([cb19678](https://github.com/jrhubott/music-assistant-server/commit/cb196781507b1ed1ac98828d2d2aadca8f6cc8a7))
- Stop the queue when another device takes over Spotify playback (#8007) ([d5a765d](https://github.com/jrhubott/music-assistant-server/commit/d5a765dbc4c040d9a12b940251b665b0f907dcca))
- Keep yt-dlp up to date for YouTube Music (#8137) ([cb55d5e](https://github.com/jrhubott/music-assistant-server/commit/cb55d5ee396d77f2ed97bdc2ffcd64cc82ec0440))
- Stop an AirPlay play echo during group setup from resuming the old queue (#8103) ([55d4ae5](https://github.com/jrhubott/music-assistant-server/commit/55d4ae5b10ab69be7a439aa54d05758f4e3a6aec))
- Sync uploaded YouTube Music music into the library (#8114) ([b340c52](https://github.com/jrhubott/music-assistant-server/commit/b340c5224bc89f75a07a923b20eb8399e6cda8a9))
- ytmusicapi fails on uploaded album playlist (#7330) ([3be29f6](https://github.com/jrhubott/music-assistant-server/commit/3be29f6408ec31874d68ea2cd3907998d13fe856))
- Fix playback stopping when the next track changes right after a track starts (#8101) ([d2a0e4a](https://github.com/jrhubott/music-assistant-server/commit/d2a0e4aeda0494c294f2462289e744547f149db4))
- Fix Apple Music start delay that grows with track length (#8099) ([6949d78](https://github.com/jrhubott/music-assistant-server/commit/6949d7840bfe33bf4b37fba4b49ea7c83c0a9676))
- Add a Bluesound player that doesn't answer at startup as unavailable (#7995) ([de4af03](https://github.com/jrhubott/music-assistant-server/commit/de4af03004d417a8a690efa3c4f85215984a7827))
- Keep adding Bluesound players when a stereo pair speaker has no presets (#7996) ([8d5f87d](https://github.com/jrhubott/music-assistant-server/commit/8d5f87d0d196d3cb3b39475d024be22924a9b1de))
- Decode HTML entities in radio stream titles (#7868) ([02e88bc](https://github.com/jrhubott/music-assistant-server/commit/02e88bc1f8ab1ea557eb09fe5568e5e9df9872c2))
- MusicCast: don't show the previous track's info while on an input like TV (#8067) ([1a0b8d8](https://github.com/jrhubott/music-assistant-server/commit/1a0b8d893ae1389da44dd348c9114dc0c2702394))
- Stop an announcement to an AirPlay group from resuming the old queue (#7959) ([6a3e9ea](https://github.com/jrhubott/music-assistant-server/commit/6a3e9eaab300b7feeabf1c5d51ba7cf94c542f76))
- Pass Sonos volume changes through quickly during AirPlay playback (#7732) ([24e485b](https://github.com/jrhubott/music-assistant-server/commit/24e485b657525bc1cf663c5f795052b6216f5e80))
- Remove CodSpeed benchmarks (#8146) ([bc94226](https://github.com/jrhubott/music-assistant-server/commit/bc94226141e4039ed5ed5cdb946499accfe96f0c))
- Fix short audio gaps in live inputs when the server briefly stalls (#8138) ([7820190](https://github.com/jrhubott/music-assistant-server/commit/78201905246ea7b9ef9027e451ce5904b7b618dd))
- Keep Spotify Connect paused when a speaker reopens its stream (#8049) ([150356f](https://github.com/jrhubott/music-assistant-server/commit/150356f48bf391b20f131ecb3f6bf1e884c555d2))
- Let Cast speakers in a Sendspin group play short sounds from the start (#8119) ([3b33ba5](https://github.com/jrhubott/music-assistant-server/commit/3b33ba536794a93593a9e9602e13bae5cef3b4a7))
- Fix missing last track when a CUE sheet lists one file per track (#8057) ([277fb34](https://github.com/jrhubott/music-assistant-server/commit/277fb34cd96dcb4b09352095e442cf73f9a74238))
- Keep HEOS groups in sync after the controller reconnects (#7994) ([6f61ebc](https://github.com/jrhubott/music-assistant-server/commit/6f61ebcace66b366595995da6d2774633bc70c37))
- …and more, see the compare link

### Frontend: no new commits

## 2.10.15.post202612092054

Built 2026-12-09 21:16 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/ef3b682ca5cc7400af1b482a7515275b59f93e3f) (ef3b682ca)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/440b64bc0a1d8d0e512d270747d25187840499f2) (440b64bc0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.15

### Server: at least 242 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/8880fa73d713...ef3b682ca5cc))

- ⬆️ Update music-assistant-frontend to 2.17.394 (#8829) ([5b5d365](https://github.com/jrhubott/music-assistant-server/commit/5b5d3651671295e20c3c4e2ef18b1768f2e424f9))
- ⬆️ Update music-assistant-models to 1.1.261 (#8830) ([622e4d7](https://github.com/jrhubott/music-assistant-server/commit/622e4d77be130a6c9a39ea447f4bc60643691650))
- Make the pause scenarios easier to read (#8828) ([c61a87e](https://github.com/jrhubott/music-assistant-server/commit/c61a87eb052db49e520905d0eed228997ec41f65))
- Make the group power-on scenarios easier to read (#8827) ([5185c6f](https://github.com/jrhubott/music-assistant-server/commit/5185c6ffd0e1c8e6d3f27fc7aeb870e23873a8ae))
- Make the smart plug scenarios easier to read (#8826) ([5b93de4](https://github.com/jrhubott/music-assistant-server/commit/5b93de4cee854a9f838725084b36c1f05240b417))
- Make the player scenario tests check what their descriptions say (#8825) ([7aa66c1](https://github.com/jrhubott/music-assistant-server/commit/7aa66c159a56acdb3cdeca687e34feb9cc1d9fb8))
- Make the player tests check what their names say (#8824) ([2f0aa88](https://github.com/jrhubott/music-assistant-server/commit/2f0aa88013fb57d928ec4952e2cb5c9d65bacacf))
- Move the player model's helper functions to a file of their own (#8811) ([642de33](https://github.com/jrhubott/music-assistant-server/commit/642de33f0602dfa7d6cca53cb61b820627e6f930))
- Make the lock ordering part of the players README easier to follow (#8815) ([09eecd1](https://github.com/jrhubott/music-assistant-server/commit/09eecd1cf5e0c585bfc1573c2e0f863c2c0350f2))
- Sort the player scenarios into chapters by topic (#8810) ([6fe1ff0](https://github.com/jrhubott/music-assistant-server/commit/6fe1ff08d1ef5e326207196b8af8c69ba13124e3))
- Keep an AirPlay group playing when one of its speakers stops responding (#8784) ([5af9785](https://github.com/jrhubott/music-assistant-server/commit/5af978538832fbf2d8af9067c7c5b4fb262eac51))
- Make the power and announcement parts of the players README easier to read (#8807) ([f6e1de7](https://github.com/jrhubott/music-assistant-server/commit/f6e1de7e0ba9cbbd0808338337fee92a8fcf032b))
- Tidy up leftovers in the player tests (#8804) ([cdcc47f](https://github.com/jrhubott/music-assistant-server/commit/cdcc47fe5ed7af951cb526eb2e32b95e8e6654a8))
- Correct the docstrings and comments of the players controller (#8797) ([4d22afb](https://github.com/jrhubott/music-assistant-server/commit/4d22afb4da8773e4278e50e5d6f79a856ebc1059))
- Make the volume and idle power off tests independent of machine load (#8805) ([ce262c8](https://github.com/jrhubott/music-assistant-server/commit/ce262c84716b297c3141a091fc3128a4004b5e2d))
- Correct the docstrings of the player models (#8794) ([68c29d0](https://github.com/jrhubott/music-assistant-server/commit/68c29d032d6c4d627aaa640680bf49216f1dddb6))
- Make the player scenario texts match their tests (#8795) ([36969a6](https://github.com/jrhubott/music-assistant-server/commit/36969a696fb323da0873af092b8b3f31d2113918))
- Correct the players controller README (#8792) ([5c0c4e7](https://github.com/jrhubott/music-assistant-server/commit/5c0c4e7ad2e5b08566beb25262a3f0a6ac4554b6))
- Measure items without a loudness value under Measured loudness (#8789) ([053c9ee](https://github.com/jrhubott/music-assistant-server/commit/053c9ee0042eabed7c374af74870a02e150f5fae))
- Play the original file from Jellyfin, without a server transcode (#8788) ([2e3984f](https://github.com/jrhubott/music-assistant-server/commit/2e3984f7c3a55bb360432a0853b86a0e306b763e))
- Local files: a recognised album gets its track titles and artists from MusicBrainz (#8785) ([9c809e5](https://github.com/jrhubott/music-assistant-server/commit/9c809e5ec303e76c9209f68ab8aadbea97d13107))
- Make the native source skip test independent of machine load (#8787) ([bbc7723](https://github.com/jrhubott/music-assistant-server/commit/bbc7723896912070054811e24ac1ea6c47eb84a4))
- Make the Sendspin timer tests independent of machine load (#8783) ([98183a8](https://github.com/jrhubott/music-assistant-server/commit/98183a8ce2f77ff28911a91e2ea5ecdf61acf9cb))
- Update Yandex Music Connect (Ynison) provider to v4.4.13: Ynison go-away handling and official-client alignment (#7220) ([d454fdb](https://github.com/jrhubott/music-assistant-server/commit/d454fdbc3f4b3c2c4e6c1446d571a86f810ac292))
- Measure radio stations again on every play with Automatic volume normalization (#8778) ([940cdcd](https://github.com/jrhubott/music-assistant-server/commit/940cdcddaac3cf9d9397f03230364c0040ffe7eb))
- Bump aioslimproto to 3.6.13 (#8782) ([444f98a](https://github.com/jrhubott/music-assistant-server/commit/444f98ad85736a58824f01a56ce5649f67a88038))
- Keep your own browser or app player available after a reconnect (#8781) ([e32d0ad](https://github.com/jrhubott/music-assistant-server/commit/e32d0ad9f90fdbfdf9a98db5a719aa9e86bf7a2e))
- Explain in the streams README when a crossfade mode change takes effect (#8779) ([d3c3370](https://github.com/jrhubott/music-assistant-server/commit/d3c3370775334e35e04db2e153d82f8e96764383))
- Local files: recognise an album without album tags through MusicBrainz (#8777) ([dcf32ba](https://github.com/jrhubott/music-assistant-server/commit/dcf32bab77051c5a0864125a75746c66163a228e))
- Make more clock-based tests independent of machine load (#8776) ([474176e](https://github.com/jrhubott/music-assistant-server/commit/474176ef50c1024583a5037ef510dcb80b0cc646))
- Report replays to the music service on speakers that fetch tracks as files (#8766) ([798e56a](https://github.com/jrhubott/music-assistant-server/commit/798e56ab0545374e055028092ab4cf66f173bb15))
- MusicBrainz: recognise an album by its track list (#8770) ([c1714ed](https://github.com/jrhubott/music-assistant-server/commit/c1714eda00e9b901d3cc888e93f1f5860502e73e))
- Show Bluesound library playback as a Library source (#7291) ([20b895c](https://github.com/jrhubott/music-assistant-server/commit/20b895c83412e5eec32f8e3b68ab8a83e39fc627))
- Keep a Sendspin stereo pair together when one speaker switches groups (#8771) ([f790005](https://github.com/jrhubott/music-assistant-server/commit/f790005391eaf9795ba49d174057e20653de5cad))
- Make your own browser or app player available over remote access (#8769) ([b90c83c](https://github.com/jrhubott/music-assistant-server/commit/b90c83cef9507862829f5714d7060fe8108c9bc9))
- Local files: album and artist from the folder for files without those tags (#8767) ([d401f33](https://github.com/jrhubott/music-assistant-server/commit/d401f3315378b9672249c9635bbecafd178ad859))
- Bump yandex-music to 3.2.3 for KION Music (v3.0.13) and Yandex Music (#8759) ([7ba6f3f](https://github.com/jrhubott/music-assistant-server/commit/7ba6f3f23add3d6bbf6226dc111f6ba15db561dd))
- Update Yandex Station provider to v1.8.1: skip link-local addresses when selecting Glagol host (#8760) ([5fe80ee](https://github.com/jrhubott/music-assistant-server/commit/5fe80ee2fefed0aa2a5bd1cc611e25571c2fc987))
- Fix missing untrusted code warning when pairing Sendspin devices (#8764) ([41f45b7](https://github.com/jrhubott/music-assistant-server/commit/41f45b756ab262e100003f8c36e6034e3bd17617))
- Keep a Sendspin speaker that left its group out until the next play (#8761) ([56ad74d](https://github.com/jrhubott/music-assistant-server/commit/56ad74da6a721be9bd278ef4623260c310597a25))
- …and more, see the compare link

### Frontend: no new commits

## 2.10.14.post202611281856

Built 2026-11-28 19:23 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/8880fa73d713a5592e348c0f76ff34c7a7f13d63) (8880fa73d)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/440b64bc0a1d8d0e512d270747d25187840499f2) (440b64bc0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.14

### Server: 32 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/418b827b3f72...8880fa73d713))

- Keep WiiM and Bose SoundTouch speakers at their own volume when AirPlay starts (#8176) ([a7af18f](https://github.com/jrhubott/music-assistant-server/commit/a7af18f396439d2557a64c4d192b06c8ea56e6d7))
- Deezer: fix audiobooks stopping after the first chapter (#8054) ([abf2e29](https://github.com/jrhubott/music-assistant-server/commit/abf2e294109762d2ef954db7815b5ac5e1c57e85))
- Check a radio station again after its address could not be reached (#8100) ([af3e64c](https://github.com/jrhubott/music-assistant-server/commit/af3e64cd3275f173f32c05402d026e060a72e209))
- Stop a WiiM on squeezelite from pausing what plays right after a stop (#7968) ([d423c08](https://github.com/jrhubott/music-assistant-server/commit/d423c08c7ec4e91423ea4ac9fabb3313ba0ed8cd))
- Keep the control connection to HomePods and Apple TVs open (#8145) ([4863556](https://github.com/jrhubott/music-assistant-server/commit/4863556623a511548adf88603fa950472ec1c6e8))
- Don't create dashboard displays for Chromecast Audio and Home Mini speakers (#7997) ([c10303e](https://github.com/jrhubott/music-assistant-server/commit/c10303e4bb846f9c1a9c3074922cfe64f4e5714d))
- Fix Spotify Connect staying silent when playback starts outside the Spotify app (#8129) ([136ad5b](https://github.com/jrhubott/music-assistant-server/commit/136ad5b68181ff9717120343bb58bc316e883f97))
- Fix Spotify Connect hanging after a stop with go-librespot (#8127) ([034b653](https://github.com/jrhubott/music-assistant-server/commit/034b6531c75c749c78c926e0dd8db38e41406088))
- Keep syncing YouTube Music tracks when an upload can't be resolved (#8130) ([80def9d](https://github.com/jrhubott/music-assistant-server/commit/80def9d66bbcfba8224809b9ad7b32d01e43a681))
- Update airplay-cli to v0.5.19 (#8200) ([bc2a792](https://github.com/jrhubott/music-assistant-server/commit/bc2a792b8096881dc1656d2facc93488a993e384))
- Bump `aiosendspin` to 11.0.0 to fix silent line-in from idle Sendspin devices (#8184) ([9acd461](https://github.com/jrhubott/music-assistant-server/commit/9acd4618b1c24ee6e97e07cd1f82fda9af0ce5fe))
- Play podcast episodes from Spotify playlists instead of failing on them as tracks (#8188) ([5e82cba](https://github.com/jrhubott/music-assistant-server/commit/5e82cbad7e86dc4441691a71565405c62fe33ea7))
- Sync Audible audiobooks that have no cover image (#7993) ([cb19678](https://github.com/jrhubott/music-assistant-server/commit/cb196781507b1ed1ac98828d2d2aadca8f6cc8a7))
- Stop the queue when another device takes over Spotify playback (#8007) ([d5a765d](https://github.com/jrhubott/music-assistant-server/commit/d5a765dbc4c040d9a12b940251b665b0f907dcca))
- Keep yt-dlp up to date for YouTube Music (#8137) ([cb55d5e](https://github.com/jrhubott/music-assistant-server/commit/cb55d5ee396d77f2ed97bdc2ffcd64cc82ec0440))
- Stop an AirPlay play echo during group setup from resuming the old queue (#8103) ([55d4ae5](https://github.com/jrhubott/music-assistant-server/commit/55d4ae5b10ab69be7a439aa54d05758f4e3a6aec))
- Sync uploaded YouTube Music music into the library (#8114) ([b340c52](https://github.com/jrhubott/music-assistant-server/commit/b340c5224bc89f75a07a923b20eb8399e6cda8a9))
- ytmusicapi fails on uploaded album playlist (#7330) ([3be29f6](https://github.com/jrhubott/music-assistant-server/commit/3be29f6408ec31874d68ea2cd3907998d13fe856))
- Fix playback stopping when the next track changes right after a track starts (#8101) ([d2a0e4a](https://github.com/jrhubott/music-assistant-server/commit/d2a0e4aeda0494c294f2462289e744547f149db4))
- Fix Apple Music start delay that grows with track length (#8099) ([6949d78](https://github.com/jrhubott/music-assistant-server/commit/6949d7840bfe33bf4b37fba4b49ea7c83c0a9676))
- Add a Bluesound player that doesn't answer at startup as unavailable (#7995) ([de4af03](https://github.com/jrhubott/music-assistant-server/commit/de4af03004d417a8a690efa3c4f85215984a7827))
- Keep adding Bluesound players when a stereo pair speaker has no presets (#7996) ([8d5f87d](https://github.com/jrhubott/music-assistant-server/commit/8d5f87d0d196d3cb3b39475d024be22924a9b1de))
- Decode HTML entities in radio stream titles (#7868) ([02e88bc](https://github.com/jrhubott/music-assistant-server/commit/02e88bc1f8ab1ea557eb09fe5568e5e9df9872c2))
- MusicCast: don't show the previous track's info while on an input like TV (#8067) ([1a0b8d8](https://github.com/jrhubott/music-assistant-server/commit/1a0b8d893ae1389da44dd348c9114dc0c2702394))
- Stop an announcement to an AirPlay group from resuming the old queue (#7959) ([6a3e9ea](https://github.com/jrhubott/music-assistant-server/commit/6a3e9eaab300b7feeabf1c5d51ba7cf94c542f76))
- Pass Sonos volume changes through quickly during AirPlay playback (#7732) ([24e485b](https://github.com/jrhubott/music-assistant-server/commit/24e485b657525bc1cf663c5f795052b6216f5e80))
- Remove CodSpeed benchmarks (#8146) ([bc94226](https://github.com/jrhubott/music-assistant-server/commit/bc94226141e4039ed5ed5cdb946499accfe96f0c))
- Fix short audio gaps in live inputs when the server briefly stalls (#8138) ([7820190](https://github.com/jrhubott/music-assistant-server/commit/78201905246ea7b9ef9027e451ce5904b7b618dd))
- Keep Spotify Connect paused when a speaker reopens its stream (#8049) ([150356f](https://github.com/jrhubott/music-assistant-server/commit/150356f48bf391b20f131ecb3f6bf1e884c555d2))
- Let Cast speakers in a Sendspin group play short sounds from the start (#8119) ([3b33ba5](https://github.com/jrhubott/music-assistant-server/commit/3b33ba536794a93593a9e9602e13bae5cef3b4a7))
- Fix missing last track when a CUE sheet lists one file per track (#8057) ([277fb34](https://github.com/jrhubott/music-assistant-server/commit/277fb34cd96dcb4b09352095e442cf73f9a74238))
- Keep HEOS groups in sync after the controller reconnects (#7994) ([6f61ebc](https://github.com/jrhubott/music-assistant-server/commit/6f61ebcace66b366595995da6d2774633bc70c37))

### Frontend: no new commits

## 2.10.13.post202611252232

Built 2026-11-25 22:57 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/418b827b3f72ba13606fb252678ee784dbd1ad3e) (418b827b3)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/440b64bc0a1d8d0e512d270747d25187840499f2) (440b64bc0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.13

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/dfdf61ddee1c...418b827b3f72))

- Fix the AirPlay Receiver sometimes not starting or stopping playback (#8065) ([00846a4](https://github.com/jrhubott/music-assistant-server/commit/00846a4a89535e441670a616b1d730f3b45f6e47))

### Frontend: no new commits

## 2.10.13.post202611232121

Built 2026-11-23 21:39 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/dfdf61ddee1c406c4918d1489c6608674e426691) (dfdf61dde)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/440b64bc0a1d8d0e512d270747d25187840499f2) (440b64bc0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.13

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/3a3b854adf22...dfdf61ddee1c))

- Fix Sendspin player takeover for legacy clients with a lowercase MAC id (#8073) ([2c0219d](https://github.com/jrhubott/music-assistant-server/commit/2c0219d3c1def8f23699e39494e211fd77ef034b))

### Frontend: no new commits

## 2.10.13.post202611211629

Built 2026-11-21 16:53 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/3a3b854adf228af6554fc465ff159760bb096795) (3a3b854ad)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/440b64bc0a1d8d0e512d270747d25187840499f2) (440b64bc0)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.13

### Server: 41 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/bef82530e2bf...3a3b854adf22))

- Party: add a TV link that shows the dashboard without signing in ([8f93183](https://github.com/jrhubott/music-assistant-server/commit/8f93183b61bf33b33f0b26e61484346e65db57f8))
- Keep a group playing when a play request on one of its speakers cannot start (#8019) ([717c241](https://github.com/jrhubott/music-assistant-server/commit/717c241dedbc78680313f85e3ff68c5edf0bad98))
- Show at most 100 releases of an artist on a music service (#8018) ([61cbb98](https://github.com/jrhubott/music-assistant-server/commit/61cbb98981aa53685fc026905f5caa762462680c))
- Don't quit Cast sessions that Music Assistant didn't start (#7811) ([8f2fdf4](https://github.com/jrhubott/music-assistant-server/commit/8f2fdf4cb0770f11b503a48601b96f5b540bb0f0))
- Use MP3 by default for most Google Cast speakers to prevent dropouts (#8014) ([64575d8](https://github.com/jrhubott/music-assistant-server/commit/64575d8b172c0e7710e26a26d094896f98f23481))
- Bump fastmcp from 3.4.7 to 3.4.10 ([a7482d0](https://github.com/jrhubott/music-assistant-server/commit/a7482d0116193e08c5391d1ad347ef29a8a47ac7))
- Bump pillow from 12.3.0 to 13.0.0 (#7128) ([183eb9d](https://github.com/jrhubott/music-assistant-server/commit/183eb9d7727ef26eeb4c359f437b5fcda6744839))
- Bump certifi from 2025.11.12 to 2026.10.19 (#7127) ([6a0b401](https://github.com/jrhubott/music-assistant-server/commit/6a0b4017936a5c4b92ac1021a20ae88f5afd389c))
- Bump aiohttp from 3.14.3 to 3.14.4 (#7110) ([6433168](https://github.com/jrhubott/music-assistant-server/commit/6433168ce8a79c8de20251849535aef01dd918e0))
- Close the first-time setup 15 minutes after the server starts (#7410) ([c2b588e](https://github.com/jrhubott/music-assistant-server/commit/c2b588ed465824192f633f22d946bc53825e53d2))
- Keep the queue on the new track after Next while the player still reports the old stream (#7955) ([8c89828](https://github.com/jrhubott/music-assistant-server/commit/8c89828308ff0221b25bde060df9de090e79a3a1))
- Keep the duplicate album check from freezing a library with many same-title albums (#7956) ([e5bd074](https://github.com/jrhubott/music-assistant-server/commit/e5bd074c47dbacf8e201797ea6454feaba06afe2))
- Show a connection error instead of "no libraries" when Plex setup cannot reach the server (#7957) ([13a568d](https://github.com/jrhubott/music-assistant-server/commit/13a568d41567c919924f93b5b867a5ecfc96c58c))
- Hide provider tokens in the failed image fetch warning (#7855) ([a57fa61](https://github.com/jrhubott/music-assistant-server/commit/a57fa61f847415f83d805e7a7889c5bd4de526cc))
- Keep a muted WiiM speaker muted when its volume changes (#7834) ([9c1db71](https://github.com/jrhubott/music-assistant-server/commit/9c1db71eb707612446de4ff896d158b4fa64bccb))
- Ask to save the SSL certificate and key before Verify (#7832) ([04b797c](https://github.com/jrhubott/music-assistant-server/commit/04b797ce97c57328e645e4e099b4984a266a31cb))
- Start fully played podcast episodes and audiobooks from the beginning (#7772) ([e4bcbf4](https://github.com/jrhubott/music-assistant-server/commit/e4bcbf4fd92b412ca49747e2a34f44ce357efc4d))
- Accept ReplayGain gain tags without a space before dB (#7767) ([d3db121](https://github.com/jrhubott/music-assistant-server/commit/d3db1216279cbd5904441ba292555c6bc170abe4))
- Delete only playlist art inside the provider's images folder (#7781) ([14456eb](https://github.com/jrhubott/music-assistant-server/commit/14456ebc94994defe7c714aae3cd6b9c2e2ced67))
- Fix tracks greyed out in a saved playlist when users share a provider type (#7774) ([6a0e87d](https://github.com/jrhubott/music-assistant-server/commit/6a0e87d11b722c593c8986b43993cddcaff02ace))
- Fix Snapcast restoring a missing 'default' stream after an announcement (#7784) ([1d13d6a](https://github.com/jrhubott/music-assistant-server/commit/1d13d6a951b78f16211b5e0f3115b0b643f9bb59))
- Fix hi-res playback failing on gen 1 HEOS speakers (#7776) ([6bc44ad](https://github.com/jrhubott/music-assistant-server/commit/6bc44adda24447e92a92299e89e62e1c1c135952))
- Explain in the log why the Sendspin Cast bridge is skipped for unsupported devices (#7775) ([a92088b](https://github.com/jrhubott/music-assistant-server/commit/a92088bcedd297755ebc0905b69827c50bb494e3))
- Play gPodder and iTunes Podcasts episodes whose guid and stream url contain a space (#7768) ([1026bb1](https://github.com/jrhubott/music-assistant-server/commit/1026bb125adaf0fa061a7e36e570361441aa72c4))
- Fix ARD Sounds account login and sync subscriptions and progress (#7645) ([708b25c](https://github.com/jrhubott/music-assistant-server/commit/708b25c698d64595fe5def876d5f57cbda54f4c3))
- ⬆️ Update music-assistant-frontend to 2.17.297.post4 (#7960) ([b6a9078](https://github.com/jrhubott/music-assistant-server/commit/b6a9078da4bf9bf6ab9b006b062f25d81a6e068f))
- Harden return URL validation and handle IdP errors at the auth callback (#7759) ([73f56bf](https://github.com/jrhubott/music-assistant-server/commit/73f56bf5fcc13a22341b298e3d8d6dbb271c7340))
- Restart playback where it was when a speaker loses its stream connection (#7878) ([17abccd](https://github.com/jrhubott/music-assistant-server/commit/17abccd351ef3697520d11c17e778a3d7f5f94a4))
- Hand the AirPlay metadata task to create_task as a coroutine ([0e1fb61](https://github.com/jrhubott/music-assistant-server/commit/0e1fb61aebc0e893683968d2fb92e56970b7a30c))
- Fix the album cover on an Apple TV, Shairport Sync pause and seek, and HomePod group drift (airplay-cli v0.5.15) (#7850) ([4f4492c](https://github.com/jrhubott/music-assistant-server/commit/4f4492cf08a9257e129680b3f28d1d62797b52bc))
- Keep album artwork on AirPlay when the next track shares the cover (#6912) ([d438d98](https://github.com/jrhubott/music-assistant-server/commit/d438d98e96d806ad1122c3c8368863ac4bdfefc5))
- Keep the album cover on an Apple TV across tracks of the same album (airplay-cli v0.5.14) (#7699) ([b1640f2](https://github.com/jrhubott/music-assistant-server/commit/b1640f2a1820e10a7eb067d4a00245716e81210b))
- Release AirPlay speakers on stop and notice when another app takes them over (airplay-cli v0.5.13) (#7673) ([6862fcd](https://github.com/jrhubott/music-assistant-server/commit/6862fcd4c8285cff0663a85f7ba8f526c731fb2a))
- Release AirPlay speakers on stop and let another app take them over (#7671) ([0d4ecb2](https://github.com/jrhubott/music-assistant-server/commit/0d4ecb27e1d55f56da1e0d376f917ad9b52c7764))
- Stop repeated AirPlay Docker address warnings in the log (#7829) ([0ce6709](https://github.com/jrhubott/music-assistant-server/commit/0ce6709041d190a40b441f29222c06cf7382e3b5))
- Keep DLNA players available after a failed event subscription renewal (#7846) ([ae8dd43](https://github.com/jrhubott/music-assistant-server/commit/ae8dd433948e696a4f8b94b0640bcfc33c90e9bc))
- Fix Smart Fades not recovering when its model download fails (#7823) ([a1dbe65](https://github.com/jrhubott/music-assistant-server/commit/a1dbe65f76a3967395b99de8da7838e51a3e86c8))
- Fix sign-in being blocked by Cloudflare for Tailscale and CGNAT addresses (#7791) ([fbc707a](https://github.com/jrhubott/music-assistant-server/commit/fbc707a746aecb27f9ce031d1a6c3661e0ac5dea))
- Reset repeat mode when entering dynamic mode (#7754) ([08c0ff4](https://github.com/jrhubott/music-assistant-server/commit/08c0ff43abc6c931b5ca7431fe293f63c108e4d4))
- Fix AirPlay 1 speakers staying silent after a live input restarts (#6819) ([7de3bdb](https://github.com/jrhubott/music-assistant-server/commit/7de3bdb61af89905eed6cd741f34dd1dd8bd236e))
- …and more, see the compare link

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/a622edcb6d31...440b64bc0a1d))

- Party: remember a TV link so the dashboard signs itself back in ([147d2d7](https://github.com/jrhubott/music-assistant-frontend/commit/147d2d712a5bd63dbb8aa16691dec9cedf4048e9))

## 2.10.12.post202611191605

Built 2026-11-19 16:23 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/bef82530e2bff150f5ecf70d217ae065adc619ee) (bef82530e)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/a622edcb6d31af88642f9a8bbbe64a1678b38ba4) (a622edcb6)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.12

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/4318416bb24a...a622edcb6d31))

- [Backport to stable] 2.17.297.post4 (#3249) ([8710763](https://github.com/jrhubott/music-assistant-frontend/commit/871076355b19c6c96f5dd38fef7147cff40bba8c))

## 2.10.12.post202611191302

Built 2026-11-19 13:21 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/bef82530e2bff150f5ecf70d217ae065adc619ee) (bef82530e)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/4318416bb24ade685a77ea9eaf7124c455bd310a) (4318416bb)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.12

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/392ba560d1a7...bef82530e2bf))

- Keep a waiting headphone zone renderer off the speaker on stable ([b5c14e5](https://github.com/jrhubott/music-assistant-server/commit/b5c14e5074e0ffef0726fa92bd94e13790d4a544))

### Frontend: no new commits

## 2.10.12.post202611181428

Built 2026-11-18 14:53 UTC from:

- server [`stable`](https://github.com/jrhubott/music-assistant-server/tree/392ba560d1a7e5faeab6a13cdf3ac504980bd0c6) (392ba560d)
- frontend [`stable`](https://github.com/jrhubott/music-assistant-frontend/tree/4318416bb24ade685a77ea9eaf7124c455bd310a) (4318416bb)

Upstream release notes: https://github.com/music-assistant/server/releases/tag/2.10.12
