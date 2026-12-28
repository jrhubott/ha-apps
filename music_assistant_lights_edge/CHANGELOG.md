# Changelog

## 2.12.0.dev202612281746

Built 2026-12-28 17:56 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/8eeed6565d26ebb7e9cdf55a0ab9b173c86d5ffb) (8eeed6565)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/781f5c2e11ae635e853572f1be9de4af39c2d7c6) (781f5c2e1)

### My changes

None in this build.

### Upstream changes

#### Server: 16 commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/7fae708d4a84...8eeed6565d26))

- Sign in with a passkey (#9490) ([70092bf](https://github.com/music-assistant/server/commit/70092bf2efb6c888df59520afce42dd7491a3803))
- Let users add passkeys to their account (#9489) ([6e294da](https://github.com/music-assistant/server/commit/6e294da21c0acba1c6b100849ddbae4e5b2ffa35))
- ⬆️ Update music-assistant-models to 1.1.280 (#9534) ([77a593c](https://github.com/music-assistant/server/commit/77a593c35e06e47d6f3653fe16b6f8ab73c6f12b))
- ⬆️ Update music-assistant-frontend to 2.17.421 (#9533) ([93a954f](https://github.com/music-assistant/server/commit/93a954f855afce605bb9347eacda4d65e212ae67))
- Play 5.1 music in surround on a Sonos Beam (Gen 2) (#9498) ([69dc507](https://github.com/music-assistant/server/commit/69dc50714ab67ced77c082ca5fd679b7cea3c892))
- Play surround music as loud as stereo music (#9507) ([b400415](https://github.com/music-assistant/server/commit/b400415824f46b1abb53d035fbd625b02ddfa665))
- Crossfade into the next track when you skip on a Sendspin player (#9506) ([4b344e5](https://github.com/music-assistant/server/commit/4b344e5b292cf0dd0fb5624f0c7b969890e62edc))
- Play 24-bit lossless on Chromecast Audio, Nest Hub and Samsung Cast speakers (#9519) ([1530791](https://github.com/music-assistant/server/commit/153079125d71394a53f4ae37fbddffd9b9441d21))
- Support 5.1 in Dolby Digital Plus for players that take it in no other codec (#9497) ([c4396da](https://github.com/music-assistant/server/commit/c4396dadd877b922f2aa9b6fd2271f4654a9cdff))
- ⬆️ Update music-assistant-models to 1.1.279 (#9525) ([afcac66](https://github.com/music-assistant/server/commit/afcac6653b39b679754ad73ed3b2f880b0ee6cbb))
- ⬆️ Update music-assistant-frontend to 2.17.420 (#9523) ([d78a9ce](https://github.com/music-assistant/server/commit/d78a9cec44060c42ffd90612a745706c7c298acd))
- Keep the DLNA renderer of a Sonos headphone zone off the speaker (#7901) ([d8b7170](https://github.com/music-assistant/server/commit/d8b7170c7d3ddeb15ed933917132662c460fed32))
- Read the format a Sendspin player asks for through the library's public property (#9484) ([d993550](https://github.com/music-assistant/server/commit/d9935506f41edf0e1bcd0b020cbc538cb766c3ce))
- Tidy up how the Sonos provider reads whether a source can be played or paused (#9483) ([dd7ff75](https://github.com/music-assistant/server/commit/dd7ff758b76166b576e982891cdaf568ec9a5b4e))
- Update airplay-cli to v0.5.35 (#9518) ([01b8e39](https://github.com/music-assistant/server/commit/01b8e3958c89dc77bff21b1fa7dc53ff687062f1))
- Search with AI: ask something new without waiting for the last answer (#9517) ([e0d2143](https://github.com/music-assistant/server/commit/e0d214337ca10d0f25700795cae14f30cf1bff78))

#### Frontend: 8 commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/2c4101f236ec...781f5c2e11ae))

- Use a lucide icon for the select mark on cards (#3826) ([29d0164](https://github.com/music-assistant/frontend/commit/29d01642e35e2834191bdc5feda6abad388d4c31))
- Read the screen size without Vuetify (#3827) ([2e038fd](https://github.com/music-assistant/frontend/commit/2e038fd556f6195217ae0abbec7ef2f4e73551f9))
- Split the provider settings page into smaller components (#3828) ([b7a562e](https://github.com/music-assistant/frontend/commit/b7a562efbfaa65e207d6fdf14f8b98be82f1709a))
- Let the dev server skip the server selection (#3829) ([260836c](https://github.com/music-assistant/frontend/commit/260836c0ab060fa0495e1401bd0f59042647d709))
- Let toasts be used while a dialog is open (#3825) ([27df50f](https://github.com/music-assistant/frontend/commit/27df50f95fcefe58d0e40c093080e309f23ea06e))
- Show an error when music fails to start from a menu or shuffle button (#3824) ([26c1cbb](https://github.com/music-assistant/frontend/commit/26c1cbb268cedd898ab6521e6c8aae2bd1a28d7f))
- Use shared item rows for chapters and bookmarks (#3800) ([c8fae70](https://github.com/music-assistant/frontend/commit/c8fae70176720e14b89bfb231b568ac98863f172))
- Make the search window calmer and offer the AI search below the results (#3822) ([ac075e3](https://github.com/music-assistant/frontend/commit/ac075e3c2d019de8654213be49cfb22f057229b5))

## 2.12.0.dev202612271944

Built 2026-12-27 19:52 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/7fae708d4a841648687c0c23d8c770089024dd73) (7fae708d4)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2c4101f236ec2914b81b2843b7b4cd6ffdd7b3c4) (2c4101f23)

### My changes

None in this build.

### Upstream changes

#### Server: 56 commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/08b3eaf318ce...7fae708d4a84))

- Give the AI engine more time to answer Search with AI (#9508) ([851fb9e](https://github.com/music-assistant/server/commit/851fb9eecfa784b11127db9c780d0cc62ff2cee3))
- Fix radio stations that are slow to answer not starting (#9510) ([3596d0f](https://github.com/music-assistant/server/commit/3596d0f1fcf6ea3e1486e0d7eb85b9ad793d741b))
- Fix Spotify podcast episodes sometimes starting partway through (#9503) ([d292092](https://github.com/music-assistant/server/commit/d2920928706f624a19e810a01c56a28a4258ed7c))
- Fix lossless playback staying silent on some Google Cast speakers (#9488) ([d5cbbee](https://github.com/music-assistant/server/commit/d5cbbeeaef10487749a4ea5a75eccef83a1fbd79))
- Round volume reported by Home Assistant and DLNA players (#9485) ([498c49e](https://github.com/music-assistant/server/commit/498c49eb727f0261368763bee9f9b59f92a9f4a5))
- Reconnect a browser or app player when its user's access changes (#9501) ([43490f8](https://github.com/music-assistant/server/commit/43490f893cb018646f1754229c818ae1f5ec0de9))
- Keep live stream now-playing info up to date on players without a position (#8908) ([e1bfcc1](https://github.com/music-assistant/server/commit/e1bfcc197490a4ac59a6fcb3d66170a3fb9ab895))
- Keep the in-place announcement tests from timing out on a busy runner (#9505) ([4311738](https://github.com/music-assistant/server/commit/4311738a99dcf1ca8393bdf519b773e826664574))
- Ask before a sign-in returns to homeassistant.local (#9500) ([e541644](https://github.com/music-assistant/server/commit/e5416441388febbd90c4042b2d57cd74bc5f7985))
- Count a password sign-in attempt from the moment it starts (#9499) ([c0bd3dc](https://github.com/music-assistant/server/commit/c0bd3dcd6d64866f83c23af5e8e60d6624a40ede))
- Let an account that plays on one player at a time take over from another player (#9458) ([2a633c6](https://github.com/music-assistant/server/commit/2a633c643476e69409230d9941acdab84f6ee8a6))
- Play radio and live sources on the Cambridge Audio NP30 (#9361) ([40af250](https://github.com/music-assistant/server/commit/40af250f48d1e309cdd7b3b46547c3d1a3569e4e))
- Keep a line-in on Sendspin groups without gaps while the server is briefly busy (#9486) ([fe9fc46](https://github.com/music-assistant/server/commit/fe9fc466e256314985f76c4188f46c6eeb33a9a4))
- Make the Spotify Soloist tests independent of runner speed (#9487) ([ceb5bb5](https://github.com/music-assistant/server/commit/ceb5bb5fa57bd18ee532dcfb89efe9e2631e5894))
- Fade the music out when you pause a Sendspin player (#9459) ([a793279](https://github.com/music-assistant/server/commit/a793279550ab4a7c6c543e6efb4351e8a68ba6a7))
- Fix flaky Soloist stop and process close tests (#9477) ([3b41671](https://github.com/music-assistant/server/commit/3b416710e12ab5260591fef2e4dab01181626d2d))
- Fix a short dropout at the start of Spotify tracks on a Raspberry Pi 5 (#9480) ([fcd3098](https://github.com/music-assistant/server/commit/fcd3098d37ed744dc961e50db5a2f9545d46add8))
- Fix a Sonos on AirPlay staying silent when you unmute it right after a mute (#9482) ([df52361](https://github.com/music-assistant/server/commit/df52361a4357e10f5b9433d8268b670f89d0b2f6))
- Shorten the delay of a line-in on Sendspin groups and let you choose it (#9476) ([a4a64e4](https://github.com/music-assistant/server/commit/a4a64e4b8e0dd0ed8afb4a9345df4fd04a56b2ec))
- Let an administrator switch off password sign-in and open a sign-in method automatically (#9461) ([cc56310](https://github.com/music-assistant/server/commit/cc5631001a328a2f934271b1cc3aac2ef1c87380))
- Play line-in and other live PCM sources a little sooner on Sendspin and AirPlay speakers (#9475) ([dc3bfa3](https://github.com/music-assistant/server/commit/dc3bfa3c1694734e3bc9a1e97ac9e4592d5d8c00))
- Bump `aiosendspin` to 14.0.2 (#9472) ([304ccab](https://github.com/music-assistant/server/commit/304ccab2d504df28728cb28b5f266e8d37cfe753))
- ⬆️ Update music-assistant-models to 1.1.278 (#9479) ([02aca04](https://github.com/music-assistant/server/commit/02aca049ae10d439421fe0644aab588aa2485352))
- ⬆️ Update music-assistant-frontend to 2.17.419 (#9478) ([b5ad985](https://github.com/music-assistant/server/commit/b5ad9850515c76fecd227ea113b3caa401444ed7))
- Stop logging an error when an MCP client drops its connection (#9474) ([00cb84b](https://github.com/music-assistant/server/commit/00cb84ba2374d945b6c22f8e13dc01ce39e789e4))
- Run MCP calls as the Home Assistant user who asked, also outside the add-on (#9473) ([c57a5fa](https://github.com/music-assistant/server/commit/c57a5fa0de6963d39b8675922164fb063fba2690))
- Show embedded covers from a WebDAV share when Verify SSL is off (#9471) ([3902fd0](https://github.com/music-assistant/server/commit/3902fd08a77a2e03cd73a7b574c1066b83cb0d26))
- Import star ratings from Plex and OpenSubsonic (#9463) ([b9ee8b5](https://github.com/music-assistant/server/commit/b9ee8b5d981db7000b39d4624eb1d077c82aed63))
- Play music under the questions of a Trivia game (#9469) ([07cd819](https://github.com/music-assistant/server/commit/07cd8199509d8bcfdc6a382f0ecd8227e662db6e))
- Hide the song to guess in the Music Quiz on speaker displays (#9462) ([f8facd7](https://github.com/music-assistant/server/commit/f8facd72c5bb902bf175cb819d5884fa87772ba1))
- Open the web app when the server's sign-in page is opened without a return address (#9470) ([fdc04a1](https://github.com/music-assistant/server/commit/fdc04a12cdba52da991ce3c08c951088ce901d63))
- Bring WiiM speakers back as their own players after the main speaker of their set is removed (#9452) ([2e83f85](https://github.com/music-assistant/server/commit/2e83f856a7813ef69cdbea158f5b58184a15d08c))
- Add more variety to an Endless Mix from a track with few similar tracks (#9460) ([28849cc](https://github.com/music-assistant/server/commit/28849cc20c284c84092bf199df502696c86aeb1b))
- Let a track play to its end when Home Assistant restarts (#9445) ([a568c67](https://github.com/music-assistant/server/commit/a568c6792ca98070586a4beaedc532df126b9407))
- Call the AI engine in one shared way from every AI feature (#9449) ([7ab674c](https://github.com/music-assistant/server/commit/7ab674cc5eb0ed78e41ae76c45c6fde95eb9d313))
- Remove songs from a playlist one after another without waiting (#9454) ([d71cba1](https://github.com/music-assistant/server/commit/d71cba1891819147efbca93b2a2814ccd305f23a))
- Send 24-bit audio to a player that only accepts 24-bit (#9453) ([e28bc7c](https://github.com/music-assistant/server/commit/e28bc7c42af6470902f75e6b1cccb695a581bee5))
- Allow accounts without a password and ask for the current password on a change (#9447) ([b39f1ee](https://github.com/music-assistant/server/commit/b39f1ee1b2c9ead521a5359ada03405c661e0c48))
- Keep an Endless Mix from one track going when its similar tracks were played recently (#9456) ([cbbd86f](https://github.com/music-assistant/server/commit/cbbd86fe395d7fb12f2992b8320c50b44bdb38e1))
- Ask before a sign-in returns to another address on the local network (#9425) ([38661be](https://github.com/music-assistant/server/commit/38661be8701552786460605604fe20d6fac7e024))
- …and more, see the compare link

## 2.12.0.dev202612271804

Built 2026-12-27 18:31 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/08b3eaf318ce7f2911192338df7cf585d8965508) (08b3eaf31)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2c4101f236ec2914b81b2843b7b4cd6ffdd7b3c4) (2c4101f23)

### My changes

#### Frontend: 1 commit

- Give the mobile volume control a thick bar with step buttons ([7dbdef8](https://github.com/jrhubott/music-assistant-frontend/commit/7dbdef86ab1d6aa88caf94846e2dce6a0ee4c47f))

### Upstream changes

#### Frontend: 3 commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/7664906902ab...2c4101f236ec))

- Ask before signing in to a server that is new on this device (#3819) ([e5acfe6](https://github.com/music-assistant/frontend/commit/e5acfe6508bf77333c50635b833b5e554aa38d8e))
- Use a saved sign-in only for the server it belongs to (#3817) ([5ec6edb](https://github.com/music-assistant/frontend/commit/5ec6edbc6e01f77bae9056dd5b62862a96d4bbfd))
- Hide the "Known issues" button for community providers (#3818) ([2408163](https://github.com/music-assistant/frontend/commit/2408163753eee3b41c499cfef95c1662e14baaf8))

## 2.12.0.dev202612271432

Built 2026-12-27 14:44 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/08b3eaf318ce7f2911192338df7cf585d8965508) (08b3eaf31)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/7664906902abf2d7481e5ed25be26a126de07b9c) (766490690)

### My changes

None in this build.

### Upstream changes

#### Frontend: 21 commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/5d6e861177df...7664906902ab))

- Sign in through the system browser in the desktop app (#3806) ([d3ffbd0](https://github.com/music-assistant/frontend/commit/d3ffbd00200795940612614d7dbb41f59b177371))
- Make the login page follow the sign-in policy (#3803) ([44b4d5a](https://github.com/music-assistant/frontend/commit/44b4d5a82ff9c604a75c60194204ba9779a84e6a))
- Add the sign-in policy to the Sign-in methods settings (#3802) ([ea69e06](https://github.com/music-assistant/frontend/commit/ea69e068e51acd3dc26c93a6c0b17baca87949ea))
- Name the music setting of a Trivia game after what it does (#3808) ([2311112](https://github.com/music-assistant/frontend/commit/231111249178895c746b85af4d6a415b66cbe2a0))
- Allow copying the version number and server details on the About page (#3809) ([0949aee](https://github.com/music-assistant/frontend/commit/0949aee6af3b269c5bc909075be3c5ffb7dbd451))
- Don't offer an admin players outside their player filter in the group controls (#3799) ([ae77a74](https://github.com/music-assistant/frontend/commit/ae77a7433a635f4b2970909e98a341abd86a0376))
- Make the title on detail pages selectable again (#3807) ([8095e33](https://github.com/music-assistant/frontend/commit/8095e33de6b95ad7eabc5d1d1bf0b073ba607243))
- Return to the page you were on after signing in with Home Assistant (#3781) ([9845f92](https://github.com/music-assistant/frontend/commit/9845f9234587b44507c47627ce1067c8fa806d29))
- Rebuild the login page with shadcn-vue components (#3801) ([96d08b3](https://github.com/music-assistant/frontend/commit/96d08b3dd0d7f2f7962a4e97c8b8b8bb3ace8847))
- Create users who sign in without a password and manage their linked sign-ins (#3793) ([2590d3f](https://github.com/music-assistant/frontend/commit/2590d3f152e770739e80acbfa4a86e5153157f0e))
- Move the connection logic of the login page into composables (#3797) ([fa23823](https://github.com/music-assistant/frontend/commit/fa23823c78b02ad4626e5ec89503c795d2d8b750))
- Show dialogs at their right size in Safari and the macOS app (#3798) ([65b2e02](https://github.com/music-assistant/frontend/commit/65b2e02661b4c331e42164f269c5a5d3d00d2b8b))
- Sign in and link with an identity provider on a plain http address (#3795) ([fe94925](https://github.com/music-assistant/frontend/commit/fe949252b8d3b1faeff05c72fae158b0d340c5b5))
- Sign in with an identity provider in the remote app (#3794) ([bf09e79](https://github.com/music-assistant/frontend/commit/bf09e799b6be32de6263a64b8535a76088f0114b))
- Ask for your current password when you change it on your profile (#3792) ([618db72](https://github.com/music-assistant/frontend/commit/618db72f76bb0a164917bcda40698d487aad8dbe))
- Show why a sign-in with an identity provider failed, next to its button (#3788) ([dc0b048](https://github.com/music-assistant/frontend/commit/dc0b0486f22a51423263fdd2c45c75cbd20790e2))
- Remove Vuetify from thumbnail cards (#3742) ([5f05bad](https://github.com/music-assistant/frontend/commit/5f05bad471f119a76adbffa305eb59c8c85e532e))
- Replace the player settings loading overlay (#3695) ([35da72b](https://github.com/music-assistant/frontend/commit/35da72b76ef489b3963e96256e9dd6c3a5afde49))
- Remove Vuetify from the menu icons and detail page colours (#3790) ([ad25a91](https://github.com/music-assistant/frontend/commit/ad25a91a83db95ced8d97a7439d9440134cdbaa7))
- Migrate MediaItemImages away from Vuetify (#3743) ([d846aeb](https://github.com/music-assistant/frontend/commit/d846aebbafd95d6e7a34a5f6be061d797f1d771e))
- Keep listing controls visible while scrolling (#3702) ([7a01c38](https://github.com/music-assistant/frontend/commit/7a01c38f7e303eb377adb0d9892159066cd20dda))

## 2.12.0.dev202612261649

Built 2026-12-26 17:10 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/08b3eaf318ce7f2911192338df7cf585d8965508) (08b3eaf31)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/5d6e861177dfe7c2decb7fdf1d6a3d439850126e) (5d6e86117)

### My changes

#### Server: 1 commit

- Stop telling clients that the install is unsupported ([bf2d6e8](https://github.com/jrhubott/music-assistant-server/commit/bf2d6e8518bf1c083022e6da81ea0323cbb93d63))

#### Frontend: 1 commit

- Name the account on Discover rows ([20089e7](https://github.com/jrhubott/music-assistant-frontend/commit/20089e70a8b96638d0c50ee4519d502f401dbb35))

### Upstream changes

#### Server: 32 commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/12d7053cd2c4...08b3eaf318ce))

- Show accented and non-Latin characters correctly on UPnP/DLNA players (#9427) ([1ccb436](https://github.com/music-assistant/server/commit/1ccb4369552141861eaab5dd9ebadc6fb5826e9c))
- Continue music after an announcement to a group that isn't playing (#9429) ([59c1f51](https://github.com/music-assistant/server/commit/59c1f515f08a61130c42f10f6b0f22fa626483cb))
- Keep a DLNA speaker shown as playing when you start another track (#9440) ([902296b](https://github.com/music-assistant/server/commit/902296bd7e5fd883eff755dc3a9d5b70f6f4d32b))
- Fix the speaker playing on when you quickly pause a new song in the Spotify app (#9435) ([f61587d](https://github.com/music-assistant/server/commit/f61587d916564555dbfe92ea4b325f3af5078f78))
- Bump aioslimproto to 3.7.2 (#9439) ([a984f02](https://github.com/music-assistant/server/commit/a984f02641f737675764bdada6debad02093a3e0))
- Play the next track right away when you press Next (#9431) ([5704ace](https://github.com/music-assistant/server/commit/5704ace98a57072724e7aa325c670ec11d1029a5))
- ⬆️ Update music-assistant-models to 1.1.276 (#9437) ([b12ff75](https://github.com/music-assistant/server/commit/b12ff7567265736f32e72ea22063b460de50e9ed))
- ⬆️ Update music-assistant-frontend to 2.17.417 (#9436) ([fc98f5e](https://github.com/music-assistant/server/commit/fc98f5e8f031916132cacba67005ce5c945ed341))
- Say what to check when your server can't be reached during setup (#9426) ([e3a10f6](https://github.com/music-assistant/server/commit/e3a10f63dba6c5631da3bb6d8a7b48c85e85e093))
- Keep the speaker group lock tests from failing when the test run pauses (#9434) ([c3a465d](https://github.com/music-assistant/server/commit/c3a465d6755babeaabd6fe3448a51ac7c9b7f99b))
- Show title, artist and album on one line on DLNA players (#9351) ([ab2db7a](https://github.com/music-assistant/server/commit/ab2db7a2023eba4936b7b98b3aac1a86c7214163))
- Search with AI: turn a description into the right search (#9421) ([cfb54d9](https://github.com/music-assistant/server/commit/cfb54d9b1012d1767c54a332baf487f88ab53bef))
- Hear Spotify Connect, line-in and other live sources sooner on AirPlay speakers (#9420) ([35fdbab](https://github.com/music-assistant/server/commit/35fdbab72cf1dbe9194cf3df341e8bc3649ef650))
- Show how each player gets its audio in the diagnostics report (#9424) ([fb8089d](https://github.com/music-assistant/server/commit/fb8089dc9709f0d934fe4e338fb9efd9b4ef9d89))
- Fix clearing a like on a track or radio station played from a URL (#9423) ([c021a12](https://github.com/music-assistant/server/commit/c021a12aaa7907b1cd53706998971c04ecb95617))
- Tell the app how many channels each speaker of a multi-channel player can play (#9422) ([d79871d](https://github.com/music-assistant/server/commit/d79871dcb1d2779d27cc0cb177ac4c9b62aa974c))
- Ask how you sign in first when you set up OpenSubsonic or Audiobookshelf (#9418) ([dee2dd6](https://github.com/music-assistant/server/commit/dee2dd6cff3b219965ab94d59d01d4c2f7bb550b))
- Try other ways to send music to a player in the troubleshooter (#9414) ([8c32395](https://github.com/music-assistant/server/commit/8c3239553044e5bb534a2eba0c368a2eb0b95f6a))
- Explain every step when you set up a provider (#9417) ([854ad7f](https://github.com/music-assistant/server/commit/854ad7ff59491b122c716b2b7e825f2afa250730))
- Add API commands to see and remove the sign-ins linked to a user (#9416) ([ea37dcb](https://github.com/music-assistant/server/commit/ea37dcb832c31b504529718ede90d1412bf6ff89))
- Play the AirPlay Receiver in sync on AirPlay speakers (#9415) ([562fddb](https://github.com/music-assistant/server/commit/562fddbddb6b6f4881c1f5f5189fd86aa7526af1))
- Make home theater sets of up to 7.1 from Sendspin speakers (#9410) ([d0f6817](https://github.com/music-assistant/server/commit/d0f6817bdd7bc5f893cb6e68f62d18490b243388))
- Refuse room correction on a 5.1 or 7.1 output with a clear message (#9380) ([da5750a](https://github.com/music-assistant/server/commit/da5750aa7ada325bec7022ba77b96d198bd3d4b5))
- Library search forgives typos and numbers written differently (#8874) ([8cec537](https://github.com/music-assistant/server/commit/8cec5378eae107de1661585983aa147fe246a7f6))
- Let an app finish a redirect sign-in with a one-time code (#9411) ([4fe6f45](https://github.com/music-assistant/server/commit/4fe6f454691a51a48f018c3f4a5d0e57345fe3f8))
- ⬆️ Update music-assistant-models to 1.1.275 (#9413) ([8fee6d8](https://github.com/music-assistant/server/commit/8fee6d8def4f0323fe8b3ea81f0bda2d723f4aa1))
- ⬆️ Update music-assistant-frontend to 2.17.416 (#9412) ([048fefa](https://github.com/music-assistant/server/commit/048fefacf86632134e6ad005ca280c6199368e3c))
- Let an OpenID Connect sign-in find, link or create its user (#9366) ([f9e041f](https://github.com/music-assistant/server/commit/f9e041fff49b75b646b852b76c7d3892ff7a597c))
- Gather the delivery quirks of a player in one list (#9409) ([edbe48f](https://github.com/music-assistant/server/commit/edbe48f19e90481ed69c13e3548ea05aa53f23ad))
- Add sign-in with an OpenID Connect provider (#9157) ([756f635](https://github.com/music-assistant/server/commit/756f635b98f892df58c2c42b33c69c72d6c9e6bb))
- Prepare continuous playback for sets with a centre or surround speakers (#9407) ([b5da0ac](https://github.com/music-assistant/server/commit/b5da0aceb94b46026f1c15a64ebc04941eaad379))
- Add a compressed playback quality for AirPlay speakers on weak Wi-Fi (#9401) ([e371dae](https://github.com/music-assistant/server/commit/e371dae66b390ea388baa0f3814504d72ab724cd))

#### Frontend: 16 commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/24f1e1a5ef4a...5d6e861177df))

- Search with AI in the search window (#3786) ([bb73d00](https://github.com/music-assistant/frontend/commit/bb73d008542435ce4201f0d792ac48d7215bb13c))
- Explain why room correction does not play on a home theater set (#3789) ([94006a7](https://github.com/music-assistant/frontend/commit/94006a78b9bcb89c3d206f984f998a2c69c1fd6b))
- Let a speaker of a multi-channel player play as many channels as it can (#3787) ([a0be9b8](https://github.com/music-assistant/frontend/commit/a0be9b8b03ea3a7e8d58f26b4aff85a2c3b6a29e))
- Pick the layout of a multi-channel player from a dropdown (#3785) ([5a86561](https://github.com/music-assistant/frontend/commit/5a86561687f2ff1c124bc68ae5557d67b1cf7f1e))
- Link and unlink the accounts you sign in with on your profile (#3782) ([91e36d2](https://github.com/music-assistant/frontend/commit/91e36d2d52048509b7b72743511f0e7649c531ed))
- Guide you through the setup of a provider step by step (#3784) ([121f8fc](https://github.com/music-assistant/frontend/commit/121f8fcef8a609e85eeb7c5b2866423977a1ed24))
- Hide the stereo impulse response on multi-channel players made of speakers (#3783) ([686a13c](https://github.com/music-assistant/frontend/commit/686a13c928b851f5be28625284f1f704f61de8de))
- Return to the page you were on after signing in with your identity provider (#3780) ([31cb27a](https://github.com/music-assistant/frontend/commit/31cb27a8c25ff8c8cae8766f0ec8df8183626498))
- Show when room correction does not play on a 5.1 or 7.1 output (#3770) ([c36ec4e](https://github.com/music-assistant/frontend/commit/c36ec4ec4f776e447a93ef9351937759b18eb7d2))
- Make multi-channel players of up to 7.1 from your speakers (#3777) ([d2bd29f](https://github.com/music-assistant/frontend/commit/d2bd29f07a4a30ca59ab5c60eb36f8cec3cce969))
- Show the group icon for bands and orchestras on the Discover timeline (#3778) ([1a5a6be](https://github.com/music-assistant/frontend/commit/1a5a6be8e5af391c57d200f18b1c7185cf7ac5a1))
- Manage sign-in methods in the settings (#3773) ([363ff9f](https://github.com/music-assistant/frontend/commit/363ff9fa79452522f3907b85c20056e6381a5508))
- Fix locked group volume when the leading player has no volume control (#3776) ([a1d565e](https://github.com/music-assistant/frontend/commit/a1d565ec689fc4d078013d2b8758d2c3ea19882d))
- Show album art on a cast dashboard with a direct connection (#3775) ([db2b601](https://github.com/music-assistant/frontend/commit/db2b601116a44a851cc6b7b32e2797f2c2e03204))
- Show every sign-in method of your server on the login page (#3774) ([374280f](https://github.com/music-assistant/frontend/commit/374280f152807278a8db7984f9abe5d4ffe161e1))
- Prepare the login page for more sign-in methods (#3772) ([406e9c9](https://github.com/music-assistant/frontend/commit/406e9c9a1ef9a5fc5b79ca9eb4d8330eb8c83f47))

## 2.12.0.dev202612261622

Built 2026-12-26 16:49 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/348cdef176d65ab16a50329da8b631dc2f90460f) (348cdef17)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/0b59b6c513c47fbe304aaae6746498948c33c505) (0b59b6c51)

### Server: 32 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/12d7053cd2c4...348cdef176d6))

- Show accented and non-Latin characters correctly on UPnP/DLNA players (#9427) ([1ccb436](https://github.com/jrhubott/music-assistant-server/commit/1ccb4369552141861eaab5dd9ebadc6fb5826e9c))
- Continue music after an announcement to a group that isn't playing (#9429) ([59c1f51](https://github.com/jrhubott/music-assistant-server/commit/59c1f515f08a61130c42f10f6b0f22fa626483cb))
- Keep a DLNA speaker shown as playing when you start another track (#9440) ([902296b](https://github.com/jrhubott/music-assistant-server/commit/902296bd7e5fd883eff755dc3a9d5b70f6f4d32b))
- Fix the speaker playing on when you quickly pause a new song in the Spotify app (#9435) ([f61587d](https://github.com/jrhubott/music-assistant-server/commit/f61587d916564555dbfe92ea4b325f3af5078f78))
- Bump aioslimproto to 3.7.2 (#9439) ([a984f02](https://github.com/jrhubott/music-assistant-server/commit/a984f02641f737675764bdada6debad02093a3e0))
- Play the next track right away when you press Next (#9431) ([5704ace](https://github.com/jrhubott/music-assistant-server/commit/5704ace98a57072724e7aa325c670ec11d1029a5))
- ⬆️ Update music-assistant-models to 1.1.276 (#9437) ([b12ff75](https://github.com/jrhubott/music-assistant-server/commit/b12ff7567265736f32e72ea22063b460de50e9ed))
- ⬆️ Update music-assistant-frontend to 2.17.417 (#9436) ([fc98f5e](https://github.com/jrhubott/music-assistant-server/commit/fc98f5e8f031916132cacba67005ce5c945ed341))
- Say what to check when your server can't be reached during setup (#9426) ([e3a10f6](https://github.com/jrhubott/music-assistant-server/commit/e3a10f63dba6c5631da3bb6d8a7b48c85e85e093))
- Keep the speaker group lock tests from failing when the test run pauses (#9434) ([c3a465d](https://github.com/jrhubott/music-assistant-server/commit/c3a465d6755babeaabd6fe3448a51ac7c9b7f99b))
- Show title, artist and album on one line on DLNA players (#9351) ([ab2db7a](https://github.com/jrhubott/music-assistant-server/commit/ab2db7a2023eba4936b7b98b3aac1a86c7214163))
- Search with AI: turn a description into the right search (#9421) ([cfb54d9](https://github.com/jrhubott/music-assistant-server/commit/cfb54d9b1012d1767c54a332baf487f88ab53bef))
- Hear Spotify Connect, line-in and other live sources sooner on AirPlay speakers (#9420) ([35fdbab](https://github.com/jrhubott/music-assistant-server/commit/35fdbab72cf1dbe9194cf3df341e8bc3649ef650))
- Show how each player gets its audio in the diagnostics report (#9424) ([fb8089d](https://github.com/jrhubott/music-assistant-server/commit/fb8089dc9709f0d934fe4e338fb9efd9b4ef9d89))
- Fix clearing a like on a track or radio station played from a URL (#9423) ([c021a12](https://github.com/jrhubott/music-assistant-server/commit/c021a12aaa7907b1cd53706998971c04ecb95617))
- Tell the app how many channels each speaker of a multi-channel player can play (#9422) ([d79871d](https://github.com/jrhubott/music-assistant-server/commit/d79871dcb1d2779d27cc0cb177ac4c9b62aa974c))
- Ask how you sign in first when you set up OpenSubsonic or Audiobookshelf (#9418) ([dee2dd6](https://github.com/jrhubott/music-assistant-server/commit/dee2dd6cff3b219965ab94d59d01d4c2f7bb550b))
- Try other ways to send music to a player in the troubleshooter (#9414) ([8c32395](https://github.com/jrhubott/music-assistant-server/commit/8c3239553044e5bb534a2eba0c368a2eb0b95f6a))
- Explain every step when you set up a provider (#9417) ([854ad7f](https://github.com/jrhubott/music-assistant-server/commit/854ad7ff59491b122c716b2b7e825f2afa250730))
- Add API commands to see and remove the sign-ins linked to a user (#9416) ([ea37dcb](https://github.com/jrhubott/music-assistant-server/commit/ea37dcb832c31b504529718ede90d1412bf6ff89))
- Play the AirPlay Receiver in sync on AirPlay speakers (#9415) ([562fddb](https://github.com/jrhubott/music-assistant-server/commit/562fddbddb6b6f4881c1f5f5189fd86aa7526af1))
- Make home theater sets of up to 7.1 from Sendspin speakers (#9410) ([d0f6817](https://github.com/jrhubott/music-assistant-server/commit/d0f6817bdd7bc5f893cb6e68f62d18490b243388))
- Refuse room correction on a 5.1 or 7.1 output with a clear message (#9380) ([da5750a](https://github.com/jrhubott/music-assistant-server/commit/da5750aa7ada325bec7022ba77b96d198bd3d4b5))
- Library search forgives typos and numbers written differently (#8874) ([8cec537](https://github.com/jrhubott/music-assistant-server/commit/8cec5378eae107de1661585983aa147fe246a7f6))
- Let an app finish a redirect sign-in with a one-time code (#9411) ([4fe6f45](https://github.com/jrhubott/music-assistant-server/commit/4fe6f454691a51a48f018c3f4a5d0e57345fe3f8))
- ⬆️ Update music-assistant-models to 1.1.275 (#9413) ([8fee6d8](https://github.com/jrhubott/music-assistant-server/commit/8fee6d8def4f0323fe8b3ea81f0bda2d723f4aa1))
- ⬆️ Update music-assistant-frontend to 2.17.416 (#9412) ([048fefa](https://github.com/jrhubott/music-assistant-server/commit/048fefacf86632134e6ad005ca280c6199368e3c))
- Let an OpenID Connect sign-in find, link or create its user (#9366) ([f9e041f](https://github.com/jrhubott/music-assistant-server/commit/f9e041fff49b75b646b852b76c7d3892ff7a597c))
- Gather the delivery quirks of a player in one list (#9409) ([edbe48f](https://github.com/jrhubott/music-assistant-server/commit/edbe48f19e90481ed69c13e3548ea05aa53f23ad))
- Add sign-in with an OpenID Connect provider (#9157) ([756f635](https://github.com/jrhubott/music-assistant-server/commit/756f635b98f892df58c2c42b33c69c72d6c9e6bb))
- Prepare continuous playback for sets with a centre or surround speakers (#9407) ([b5da0ac](https://github.com/jrhubott/music-assistant-server/commit/b5da0aceb94b46026f1c15a64ebc04941eaad379))
- Add a compressed playback quality for AirPlay speakers on weak Wi-Fi (#9401) ([e371dae](https://github.com/jrhubott/music-assistant-server/commit/e371dae66b390ea388baa0f3814504d72ab724cd))

### Frontend: 16 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/24f1e1a5ef4a...0b59b6c513c4))

- Search with AI in the search window (#3786) ([bb73d00](https://github.com/jrhubott/music-assistant-frontend/commit/bb73d008542435ce4201f0d792ac48d7215bb13c))
- Explain why room correction does not play on a home theater set (#3789) ([94006a7](https://github.com/jrhubott/music-assistant-frontend/commit/94006a78b9bcb89c3d206f984f998a2c69c1fd6b))
- Let a speaker of a multi-channel player play as many channels as it can (#3787) ([a0be9b8](https://github.com/jrhubott/music-assistant-frontend/commit/a0be9b8b03ea3a7e8d58f26b4aff85a2c3b6a29e))
- Pick the layout of a multi-channel player from a dropdown (#3785) ([5a86561](https://github.com/jrhubott/music-assistant-frontend/commit/5a86561687f2ff1c124bc68ae5557d67b1cf7f1e))
- Link and unlink the accounts you sign in with on your profile (#3782) ([91e36d2](https://github.com/jrhubott/music-assistant-frontend/commit/91e36d2d52048509b7b72743511f0e7649c531ed))
- Guide you through the setup of a provider step by step (#3784) ([121f8fc](https://github.com/jrhubott/music-assistant-frontend/commit/121f8fcef8a609e85eeb7c5b2866423977a1ed24))
- Hide the stereo impulse response on multi-channel players made of speakers (#3783) ([686a13c](https://github.com/jrhubott/music-assistant-frontend/commit/686a13c928b851f5be28625284f1f704f61de8de))
- Return to the page you were on after signing in with your identity provider (#3780) ([31cb27a](https://github.com/jrhubott/music-assistant-frontend/commit/31cb27a8c25ff8c8cae8766f0ec8df8183626498))
- Show when room correction does not play on a 5.1 or 7.1 output (#3770) ([c36ec4e](https://github.com/jrhubott/music-assistant-frontend/commit/c36ec4ec4f776e447a93ef9351937759b18eb7d2))
- Make multi-channel players of up to 7.1 from your speakers (#3777) ([d2bd29f](https://github.com/jrhubott/music-assistant-frontend/commit/d2bd29f07a4a30ca59ab5c60eb36f8cec3cce969))
- Show the group icon for bands and orchestras on the Discover timeline (#3778) ([1a5a6be](https://github.com/jrhubott/music-assistant-frontend/commit/1a5a6be8e5af391c57d200f18b1c7185cf7ac5a1))
- Manage sign-in methods in the settings (#3773) ([363ff9f](https://github.com/jrhubott/music-assistant-frontend/commit/363ff9fa79452522f3907b85c20056e6381a5508))
- Fix locked group volume when the leading player has no volume control (#3776) ([a1d565e](https://github.com/jrhubott/music-assistant-frontend/commit/a1d565ec689fc4d078013d2b8758d2c3ea19882d))
- Show album art on a cast dashboard with a direct connection (#3775) ([db2b601](https://github.com/jrhubott/music-assistant-frontend/commit/db2b601116a44a851cc6b7b32e2797f2c2e03204))
- Show every sign-in method of your server on the login page (#3774) ([374280f](https://github.com/jrhubott/music-assistant-frontend/commit/374280f152807278a8db7984f9abe5d4ffe161e1))
- Prepare the login page for more sign-in methods (#3772) ([406e9c9](https://github.com/jrhubott/music-assistant-frontend/commit/406e9c9a1ef9a5fc5b79ca9eb4d8330eb8c83f47))

## 2.12.0.dev202612251743

Built 2026-12-25 17:54 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/12d7053cd2c4780d0a02ff5f5872d2b45a1ca9bd) (12d7053cd)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/24f1e1a5ef4a96ea12437bf6b2deca78688015f7) (24f1e1a5e)

### Server: 38 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/622959ad38b8...12d7053cd2c4))

- Use one callback address for all sign-in methods (#7873) ([6678688](https://github.com/jrhubott/music-assistant-server/commit/6678688f4f4450875b81d449949b391bd392e32e))
- Prepare the sound of home theater sets with more than two speakers (#9403) ([90840ca](https://github.com/jrhubott/music-assistant-server/commit/90840ca5e1a33b67db8b38d2d20d5a1652275823))
- Update airplay-cli to v0.5.34 (#9408) ([8097f26](https://github.com/jrhubott/music-assistant-server/commit/8097f26a0f90c6a1ec08a9f2f35d30dd6e116c70))
- Fix HEOS failing on 2GB of continuous WAV data  (#9367) ([d20ec47](https://github.com/jrhubott/music-assistant-server/commit/d20ec472677065a3426808d7ce6c150635b760ce))
- Fix two AirPlay tests that sometimes failed for no reason (#9406) ([b5f6416](https://github.com/jrhubott/music-assistant-server/commit/b5f6416c32a2b2cbcddc806dbea09a252ea0a50a))
- Keep the loudness and bass of stereo music the same with every Stereo upmix choice (#9395) ([9cfeff9](https://github.com/jrhubott/music-assistant-server/commit/9cfeff956713ac2710911807c096ee4d218fd807))
- Move the Home Assistant sign-in into the hass_auth provider (#7872) ([1c8cc35](https://github.com/jrhubott/music-assistant-server/commit/1c8cc35d70d0577d0e539d0377c45c6f005fbbd8))
- Keep a skip when music is added to the queue right after it (#9394) ([c7eb130](https://github.com/jrhubott/music-assistant-server/commit/c7eb130bc6a37c425837aa5f350e5faf815e66d2))
- Keep AirPlay speakers in their group when they briefly drop off the network (#9393) ([2dcf4d7](https://github.com/jrhubott/music-assistant-server/commit/2dcf4d7f6990c6976556229d02ec89bc7ea62d08))
- Bump `aiosendspin` to 14.0.1 (#9372) ([c1feea6](https://github.com/jrhubott/music-assistant-server/commit/c1feea6766cf8903fbd160b6d818beca31f763d2))
- Move Zvuk Music to the community catalog (#9396) ([4d724f0](https://github.com/jrhubott/music-assistant-server/commit/4d724f01ad37e46c97c1c875c473c0261ef1ad6d))
- Play AirPlay Receiver audio exactly in time on Sendspin players (#9374) ([a4073cf](https://github.com/jrhubott/music-assistant-server/commit/a4073cfbfc31e75cc71ad774961c475ee39616a9))
- Keep the quality and play times of AirPlay audio in the AirPlay Receiver (#9373) ([c60af6a](https://github.com/jrhubott/music-assistant-server/commit/c60af6a3f14a79bb378ad9578ac18254b9ff2e68))
- Update the base image to 1.8.0 (#9402) ([70a53f1](https://github.com/jrhubott/music-assistant-server/commit/70a53f135d985f886e08d1fafe17ce65d6ac5644))
- Pick up a multi-channel player from its speakers without writing it back to them (#9398) ([a4f0b80](https://github.com/jrhubott/music-assistant-server/commit/a4f0b809957140cdd040f286e78a25b5b506a295))
- Add the auth provider base class and its wiring (#7826) ([af2fca7](https://github.com/jrhubott/music-assistant-server/commit/af2fca7b2103ed264554f4a8d2bf4fce758601ab))
- Let the AirPlay Receiver receive AirPlay 2 (#9371) ([11ce785](https://github.com/jrhubott/music-assistant-server/commit/11ce7857a8cb70f2c300160be9042d9ac046f45e))
- Share the AirPlay clock daemon between providers (#9370) ([e06ec2a](https://github.com/jrhubott/music-assistant-server/commit/e06ec2a9f8d89518cf495bfad87bb7db30f640ad))
- Prepare adding and removing two speakers of a multi-channel player at once (#9388) ([17f22fa](https://github.com/jrhubott/music-assistant-server/commit/17f22fa1b306831e6f80c8e4d5c18d0213a3f9c2))
- Fix a random failure of the blind comparison test (#9400) ([14a69fb](https://github.com/jrhubott/music-assistant-server/commit/14a69fbeec77400a0b17e64e17ba5882385b6a64))
- Add an OpenID Connect client for the authorization code flow (#8863) ([9b9539f](https://github.com/jrhubott/music-assistant-server/commit/9b9539f7c78a989b8e8a8239c0496b857e4fb941))
- Don't show an AirPlay Receiver as paused right after it starts (#9399) ([977e750](https://github.com/jrhubott/music-assistant-server/commit/977e75069f62d6bc0924f55df641622ef952b73a))
- Build the AirPlay Receiver's shairport-sync with AirPlay 2 support (#9369) ([f77ea3a](https://github.com/jrhubott/music-assistant-server/commit/f77ea3a7548acaf1ffa0568052248ff950960733))
- Keep a new server's background lookups within its proxy budget (#9391) ([8cef7db](https://github.com/jrhubott/music-assistant-server/commit/8cef7db85ba7da9257c01766dafafdd6558dd957))
- Let an empty group take a speaker that is playing its own input (#9382) ([09c6747](https://github.com/jrhubott/music-assistant-server/commit/09c67477971f31a9f62f81753d29fd2bdad800c4))
- YouTube Music: pace every request of a library sync (#9392) ([26976cd](https://github.com/jrhubott/music-assistant-server/commit/26976cd53fbac223e2182b2e9098b615097679f5))
- ⬆️ Update music-assistant-frontend to 2.17.415 (#9397) ([ed38f7d](https://github.com/jrhubott/music-assistant-server/commit/ed38f7d5dd3b789bc8df7d878a21d23e8ddafb4d))
- Skip an unchanged library sync again when the same item keeps failing (#9389) ([00cc63e](https://github.com/jrhubott/music-assistant-server/commit/00cc63ecf7023db1daa8337f79bad3669387d56c))
- Rename the Stereo sources setting to Stereo upmix (#9390) ([9066f14](https://github.com/jrhubott/music-assistant-server/commit/9066f1496ab1392b094fda608aeec674068471a8))
- Show an external source when another app plays to a Sonos speaker (#9385) ([19c5039](https://github.com/jrhubott/music-assistant-server/commit/19c5039f7ca4805da1265b9a5ebbec930cde1062))
- Show the in-app page features in the demo plugin (#9352) ([305ab2d](https://github.com/jrhubott/music-assistant-server/commit/305ab2dd6c8e067a08cb0dd859af470bb7a8c163))
- Add bass management for 5.1 and 7.1 players (#9387) ([7a33484](https://github.com/jrhubott/music-assistant-server/commit/7a334844eaf74dab30c98063a928a7dd76cb4410))
- Add MCP tools to list and remove playlist items (#9377) ([1c2980a](https://github.com/jrhubott/music-assistant-server/commit/1c2980aba6335f9d596874198a7addbdbcbc7b10))
- Let a menu action open the provider's own page (#9348) ([1345b29](https://github.com/jrhubott/music-assistant-server/commit/1345b299c4a278cca136ae2250674a2cddc84588))
- Play the surround channels of 5.1 music on the side speakers of a 7.1 player (#9383) ([6c82e2f](https://github.com/jrhubott/music-assistant-server/commit/6c82e2ffb5ca76ba9ad3879859d43c2be6b442eb))
- Prepare Sendspin sessions for speakers that share a 5.1 or 7.1 layout (#9384) ([519de66](https://github.com/jrhubott/music-assistant-server/commit/519de6637901bebea846228806a7a04d464e1679))
- Background lookups can no longer use up the proxy budget of user actions (#9381) ([942ef93](https://github.com/jrhubott/music-assistant-server/commit/942ef93f93866be70864efc085426742e8ca541f))
- Update airplay-cli to v0.5.33 (#9386) ([dd8d278](https://github.com/jrhubott/music-assistant-server/commit/dd8d278c4b615486fcc2aa76231d42226c177d2e))

### Frontend: no new commits

## 2.12.0.dev202612242335

Built 2026-12-25 00:01 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/622959ad38b811f5b29b57e2a5704adf7f81d71a) (622959ad3)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/24f1e1a5ef4a96ea12437bf6b2deca78688015f7) (24f1e1a5e)

### Server: 11 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/14f9b26f065e...622959ad38b8))

- Keep the reported crossfade when a player fetches a track in parts ([6a3749e](https://github.com/jrhubott/music-assistant-server/commit/6a3749ebcc4073ab5ad305d9717621c4e4711200))
- Play speaker distances on 5.1 and 7.1 players only (#9376) ([9c92a32](https://github.com/jrhubott/music-assistant-server/commit/9c92a328e360d240824eed17bb7ff0fca89a53a1))
- Add ListenBrainz as a provider for the top tracks of an artist (#9379) ([e3a3c70](https://github.com/jrhubott/music-assistant-server/commit/e3a3c70cd35852b5154a2efba4a38c3ea0fc2173))
- Log a short warning when an artist's top tracks or albums can't be fetched (#9375) ([4a794c6](https://github.com/jrhubott/music-assistant-server/commit/4a794c64162e737124f6920000e44e285a2bbfe2))
- Leave personal details out of the server log you download (#9368) ([bf34867](https://github.com/jrhubott/music-assistant-server/commit/bf34867072d74609da3701bfc147c561a3de39bb))
- Play 5.1 and 7.1 on Sendspin players (#9365) ([e88f116](https://github.com/jrhubott/music-assistant-server/commit/e88f116bb472a93d015ede099a2ddf26d41e6f96))
- Keep a device with AirPlay and its own Sendspin client as one player (#9340) ([d4d0314](https://github.com/jrhubott/music-assistant-server/commit/d4d0314e06c187527f237ba16a68fda6220074d8))
- Fix Jellyfin songs not being matched with the same song from other sources (#9364) ([9949130](https://github.com/jrhubott/music-assistant-server/commit/994913057d7b6b2b63b96ed710661d499cfd1965))
- Let a player protocol that pulls its audio choose the channel count (#9358) ([7f6d987](https://github.com/jrhubott/music-assistant-server/commit/7f6d98733f01f490914d45e0cb58b84eda20acab))
- Set DSP per speaker on 5.1 and 7.1 players (#9363) ([015fabd](https://github.com/jrhubott/music-assistant-server/commit/015fabdf8de56a44ce36872d922b56e84e8c6498))
- ⬆️ Update music-assistant-models to 1.1.274 (#9360) ([61704c3](https://github.com/jrhubott/music-assistant-server/commit/61704c3a2413f8983e41377d84667de0cc313ac2))

### Frontend: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/7a24b4747693...24f1e1a5ef4a))

- Hide the unsupported installation banner ([3a16627](https://github.com/jrhubott/music-assistant-frontend/commit/3a16627a7995bf625ba895227601ae101f9ec6d0))
- Offer the speaker distance filter on 5.1 and 7.1 players only (#3769) ([ad18920](https://github.com/jrhubott/music-assistant-frontend/commit/ad18920dbd3b2fcc1bba4126501b9dbfab41a810))
- Leave personal details out of the server log you download (#3768) ([abb77c2](https://github.com/jrhubott/music-assistant-frontend/commit/abb77c2dcd710a2538daf726db35cfc0a56cffbd))
- Let a provider page ask the user to pick music (#3767) ([3c0c943](https://github.com/jrhubott/music-assistant-frontend/commit/3c0c943eee25b020b2642e5b4338535d05971a6b))
- Add DSP settings per speaker for 5.1 and 7.1 players (#3744) ([fd7014a](https://github.com/jrhubott/music-assistant-frontend/commit/fd7014a094cd7e92243f1f2d5bbced838af98169))

## 2.12.0.dev202612241635

Built 2026-12-24 16:52 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/14f9b26f065e3b5c471df895b14de558f9302f80) (14f9b26f0)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/7a24b47476933fbd435c6e70adae2cbb63c740ae) (7a24b4747)

### Server: 87 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/e032cc81da04...14f9b26f065e))

- Skip the Tidal library sync when the collection did not change (#9354) ([348f825](https://github.com/jrhubott/music-assistant-server/commit/348f825a798cc2e776538ffaf1d12b3267b445b4))
- ⬆️ Update music-assistant-frontend to 2.17.414 (#9362) ([9247fd4](https://github.com/jrhubott/music-assistant-server/commit/9247fd4bb56c605df5c6aba36905b29dcfdb6e93))
- Keep a Tidal track in the library after Tidal replaced its id (#9359) ([5a0f25d](https://github.com/jrhubott/music-assistant-server/commit/5a0f25dd5167228f2d42f03f5790f1629ec3a77f))
- Skip the Spotify library sync when the library did not change (#9356) ([da0a76f](https://github.com/jrhubott/music-assistant-server/commit/da0a76fe7880a95872c08839024e4cac50b50667))
- ⬆️ Update music-assistant-frontend to 2.17.413 (#9355) ([6a93c53](https://github.com/jrhubott/music-assistant-server/commit/6a93c53adf0cd3f1da758e522fbf946f0a1b819f))
- Skip the Qobuz library sync when the favourites did not change (#9353) ([5cbafa1](https://github.com/jrhubott/music-assistant-server/commit/5cbafa19519f9a906681523c98f320315bdd76d1))
- Sync the library of streaming services once a day instead of twice (#9346) ([c1dd350](https://github.com/jrhubott/music-assistant-server/commit/c1dd35085694054ddaa19c41b910e4c0a69c31ec))
- Fix audiobooks of several files keeping the length and chapters of one part (#9336) ([b2628db](https://github.com/jrhubott/music-assistant-server/commit/b2628dbb4bc36e5b5dee1eb4978f233695d1d3ba))
- Don't keep restarting a Sonos speaker that can't reach Music Assistant (#9349) ([cbf7d6a](https://github.com/jrhubott/music-assistant-server/commit/cbf7d6a0e64dfb1e80d091b3b19873f3b43bbbad))
- Carry request bodies over Remote Access (#9347) ([b0e5fe6](https://github.com/jrhubott/music-assistant-server/commit/b0e5fe60c97f2ed5ffef74553b5972b79a5efb2b))
- Read only what is new from a Spotify library after a change (#9345) ([6a4860a](https://github.com/jrhubott/music-assistant-server/commit/6a4860a40d624e9ddd70a014303cd896665e55f6))
- Let Sonos music play on without a restart when the leading speaker is removed from its group (#9296) ([d61d402](https://github.com/jrhubott/music-assistant-server/commit/d61d4023ab658cb20098040f30bd907ffb515023))
- Let a dashboard on a Cast display try a direct connection to the server (#9331) ([80c3294](https://github.com/jrhubott/music-assistant-server/commit/80c329486e70b119d3fae5eebac0e7242d3f6557))
- Let every music provider skip a library sync when nothing changed (#9343) ([ef6ccfb](https://github.com/jrhubott/music-assistant-server/commit/ef6ccfbae43e88eaea977c39ace39ad97d4feeec))
- Fix playback stutter while Plex loads search results, albums and artists (#9342) ([28c74ff](https://github.com/jrhubott/music-assistant-server/commit/28c74ff4cca69eff2bb1142d457a7f212c791c36))
- Open the app faster on a next visit by letting the browser keep its files (#9344) ([2b16197](https://github.com/jrhubott/music-assistant-server/commit/2b16197837354a498d6705cd923a4b1193acc926))
- Leave more personal details out of the diagnostics report (#9333) ([42f324d](https://github.com/jrhubott/music-assistant-server/commit/42f324d0a88aef315d59e503d75e7135015c178f))
- Repair explicit albums that play the clean version with Refresh item (#9335) ([3447fc3](https://github.com/jrhubott/music-assistant-server/commit/3447fc323a2a0427459ac2d29a2b609ceeb2af88))
- Let any player that plays alone get 5.1 or 7.1, and add a demo player for it (#9334) ([dcff147](https://github.com/jrhubott/music-assistant-server/commit/dcff147e7df2418c6abf74414661ac89a6b8f95b))
- Fix liked Spotify songs that could not be removed from the library (#9311) ([1264c5f](https://github.com/jrhubott/music-assistant-server/commit/1264c5f69d1f2b9c18cadd548f645b347c7ebf7c))
- Don't play the clean version of an explicit album from another service (#9330) ([618dd31](https://github.com/jrhubott/music-assistant-server/commit/618dd3197ebeedfd6ae90bea078d4f68b6a461cf))
- Correct the lip sync when you AirPlay a video to a player (#9326) ([e767659](https://github.com/jrhubott/music-assistant-server/commit/e7676596fa232c92ac9c5a70ee088172faa7427a))
- Send fewer requests to ARD Audiothek for podcast episodes (#9327) ([d2cf1b0](https://github.com/jrhubott/music-assistant-server/commit/d2cf1b03264357d87e06ae40414901a108e11b79))
- Fix two playback tests that fail now and then (#9332) ([fc580e2](https://github.com/jrhubott/music-assistant-server/commit/fc580e2f79d89a2fc63cdaaacccf992bf9421e49))
- Send fewer requests to Storytel (#9329) ([089aff0](https://github.com/jrhubott/music-assistant-server/commit/089aff03550582fbf4d520511d082afde3ca19f5))
- Save a long queue as a playlist without looking up every song (#9324) ([fa6f72b](https://github.com/jrhubott/music-assistant-server/commit/fa6f72bb690b7a9778c10802e15733fc68e1b0fa))
- Create the notes of a big release in a minute instead of 18 (#9328) ([7538b50](https://github.com/jrhubott/music-assistant-server/commit/7538b50ed6c64c1f274d493526cfed96f8e7a5d9))
- Let Sonos music play on without a restart when the leading speaker leaves its group in the Sonos app (#9290) ([67b60ea](https://github.com/jrhubott/music-assistant-server/commit/67b60eadcc4d16bce4514296a58aa19befbb6088))
- Fix Plex songs not being matched with the same song from other sources (#9321) ([0392ff5](https://github.com/jrhubott/music-assistant-server/commit/0392ff52fc5437ea8368dfc132f36d8918926311))
- Choose how stereo music plays on a 5.1 or 7.1 player (#9325) ([a0d8311](https://github.com/jrhubott/music-assistant-server/commit/a0d8311a543408767ae943892a0d61b4139614a4))
- Play a song from another service when the first one that has it can't play it (#9317) ([19305e6](https://github.com/jrhubott/music-assistant-server/commit/19305e6f8d8cc093eab94d638947529502ff5799))
- Switch off a playing group leader without a five second wait (#9322) ([5582d2d](https://github.com/jrhubott/music-assistant-server/commit/5582d2d46af6e4c024252f3d6199831a02506bc5))
- Reuse cached search results when a term is typed with other capitals or spaces (#9320) ([c0fd8cd](https://github.com/jrhubott/music-assistant-server/commit/c0fd8cdfb6a34ab8a93dd8c51193708a2a0e339b))
- Play 5.1 and 7.1 audio on players that support it (#9300) ([5bbdb16](https://github.com/jrhubott/music-assistant-server/commit/5bbdb16c436fc375821cfba77d30dc72b495c187))
- Add OpenSubsonic music folder scoping (#9244) ([e2ab569](https://github.com/jrhubott/music-assistant-server/commit/e2ab5698139270fdcbfede0993ccce25ec224d65))
- Keep HEOS speakers playing over HEOS after a short connection loss (#9319) ([48c3e69](https://github.com/jrhubott/music-assistant-server/commit/48c3e692e11f54a930acd217359feaf858fc173b))
- Recognize Music Assistant's own Sendspin players by a role they announce (#9313) ([d4a12ba](https://github.com/jrhubott/music-assistant-server/commit/d4a12bad4d54bf99beb2c33da5befbd1ce945fb8))
- Copy long playlists to Music Assistant without looking up every song (#9314) ([a3acb2e](https://github.com/jrhubott/music-assistant-server/commit/a3acb2e567741cc92dbe8bc0169412e4bb87fe24))
- Count the listening time of tracks outside the library (#9315) ([9e71e65](https://github.com/jrhubott/music-assistant-server/commit/9e71e65427255e29f55e7e7affbda8f131ac37c6))
- ⬆️ Update music-assistant-models to 1.1.273 (#9318) ([83cd00e](https://github.com/jrhubott/music-assistant-server/commit/83cd00e1db38200d941be26cd97209061f86a702))
- …and more, see the compare link

### Frontend: 37 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/c0e43a710935...7a24b4747693))

- Show provider pages inside the app (#3764) ([5505139](https://github.com/jrhubott/music-assistant-frontend/commit/5505139384fd3d7c5398a402615aefd94a54268b))
- Open a provider's own page from its menu actions (#3762) ([ad79a6e](https://github.com/jrhubott/music-assistant-frontend/commit/ad79a6eb1320fc1d98283aa917e7106bf7a2a50f))
- Let a cast dashboard try a direct connection before Remote Access (#3752) ([cc83f54](https://github.com/jrhubott/music-assistant-frontend/commit/cc83f54b86cd8fa36a19435cb3ddd62983b748e1))
- Keep the progress bar on the party screen moving and make it lighter (#3765) ([0521f47](https://github.com/jrhubott/music-assistant-frontend/commit/0521f47e4b4ab30d550c426140b77ad294885802))
- Say what the diagnostics report leaves out next to its download button (#3761) ([90fbd94](https://github.com/jrhubott/music-assistant-frontend/commit/90fbd941b43b5ace602aaeae650f4b69d758d7f6))
- Only move the now playing bars in the player list (#3758) ([365131b](https://github.com/jrhubott/music-assistant-frontend/commit/365131b1564331b9ee1cf0cf04411071006f7970))
- Open the app faster by sending its files compressed (#3760) ([29ec984](https://github.com/jrhubott/music-assistant-frontend/commit/29ec9848441aafc00275cdcfa12b75a76e570d4a))
- Start faster by loading only the language you use (#3757) ([793124f](https://github.com/jrhubott/music-assistant-frontend/commit/793124f01f772cab0d40f385188ba9bf1080b036))
- Load a much smaller background image on Discover (#3759) ([115e81f](https://github.com/jrhubott/music-assistant-frontend/commit/115e81f86eb8c896784ffc333d9a62fa6e8a8ff5))
- Make the progress bar of the player lighter on older devices (#3756) ([ffa0729](https://github.com/jrhubott/music-assistant-frontend/commit/ffa07296ed7575a8c2a7c4035246dab0bb4c2557))
- Use still icons for Autoplay, Crossfade, Shuffle and Lyrics in the player (#3751) ([563a690](https://github.com/jrhubott/music-assistant-frontend/commit/563a6907f55ac4d47b8892ee5df30f50b5aff728))
- Show on the DSP page which filters are skipped on 5.1 and 7.1 (#3750) ([840fc37](https://github.com/jrhubott/music-assistant-frontend/commit/840fc378030f854150705bbc632237b521ac113b))
- Tell when greyed-out songs are left out of a playlist (#3748) ([6986ae7](https://github.com/jrhubott/music-assistant-frontend/commit/6986ae7d67d9168455c264ab52701eea2389a8f5))
- Drop the library note from the listening time card on the Statistics page (#3749) ([4cfcac5](https://github.com/jrhubott/music-assistant-frontend/commit/4cfcac516dece48b3e94ee179ee29aa88990dd9f))
- Open the seasonal wrap by itself once per season (#3691) ([a6bd9af](https://github.com/jrhubott/music-assistant-frontend/commit/a6bd9af73895946f481e8f3a1ae9a89833e5219a))
- Add the wrap-up slide with the season mix to the seasonal wrap (#3688) ([6e8dbec](https://github.com/jrhubott/music-assistant-frontend/commit/6e8dbec627f20d60bb98c6a1e2972ef481d3e3ca))
- Add the listening and taste slides to the seasonal wrap (#3687) ([29dfd05](https://github.com/jrhubott/music-assistant-frontend/commit/29dfd0599c4dfe8e02d9fe50242d4f575715a6e0))
- Add the top artists and top tracks slides to the seasonal wrap (#3680) ([814914c](https://github.com/jrhubott/music-assistant-frontend/commit/814914c683ba6515cc815d072954b5426c140ff1))
- Add the seasonal wrap dialog and banner (#3678) ([c16dd09](https://github.com/jrhubott/music-assistant-frontend/commit/c16dd095287eb17997d56ddc277bb8b890dcaf2b))
- Let the web player announce itself as a Music Assistant player (#3747) ([e18e80c](https://github.com/jrhubott/music-assistant-frontend/commit/e18e80c3f68753acd92ede8c70ea305c9699b2f2))
- Fix Home Assistant sign-in inside a Webpage dashboard (#3662) ([134944e](https://github.com/jrhubott/music-assistant-frontend/commit/134944e4d6b1bf941b5e481bf59121c12578ae45))
- Space out the party guest page and drop empty token chip frames on phones (#3709) ([04fc952](https://github.com/jrhubott/music-assistant-frontend/commit/04fc9525354bae5fcd340637cc963b46ccdb2ae6))
- Keep dialog text sharp in the Linux desktop app (#3733) ([e5053ff](https://github.com/jrhubott/music-assistant-frontend/commit/e5053ff721095ac781286ed0aef43d82319f0130))
- Stop the Autoplay and Crossfade icon animations while playback is paused (#3732) ([0681686](https://github.com/jrhubott/music-assistant-frontend/commit/068168653f179d1fb80b36fb1d7275054de89c19))
- Add a virtual bass switch to the room correction sound settings (#3745) ([4facfaf](https://github.com/jrhubott/music-assistant-frontend/commit/4facfaf98436c43545443b9f52c05772e88bd2f3))
- Compare room correction versions blind (#3721) ([eecf194](https://github.com/jrhubott/music-assistant-frontend/commit/eecf1944b27eb9f59ecb3bdc3109bb3c55e408b9))
- Explain the measured room in About your room (#3720) ([a2bb3d5](https://github.com/jrhubott/music-assistant-frontend/commit/a2bb3d570e89d248153ed5a08bc47dc997cc0e2b))
- Keep the recordings of a room correction measurement (#3719) ([1b97a16](https://github.com/jrhubott/music-assistant-frontend/commit/1b97a160197769fd570ce3dd945ba6b66ca9aa0d))
- Measure a room with a microphone calibration file (#3718) ([5f6ac94](https://github.com/jrhubott/music-assistant-frontend/commit/5f6ac947cbc6f29e44d7ba2aa9db00d3434feb77))
- Change a saved room correction (#3717) ([4044af8](https://github.com/jrhubott/music-assistant-frontend/commit/4044af8b75674fbfbe9e3ec64456fd5b53f261f1))
- Follow a room correction measurement from another device (#3716) ([bb68a24](https://github.com/jrhubott/music-assistant-frontend/commit/bb68a24d42416c4060f9f75ee060996b86b398c8))
- Add advanced settings to a room correction result (#3715) ([028f623](https://github.com/jrhubott/music-assistant-frontend/commit/028f623747a94dcf33b93cbadf92fca83a3b8ce5))
- Keep comparing a room correction while you browse (#3714) ([01359ee](https://github.com/jrhubott/music-assistant-frontend/commit/01359ee0720a591716f59bf9ff5efa500a9c4e18))
- Hear a room correction before saving it (#3713) ([55cb7ff](https://github.com/jrhubott/music-assistant-frontend/commit/55cb7fffe7bfd5021a963bbda3051cf6416e3fc4))
- Measure a room for room correction in the desktop app (#3712) ([9824092](https://github.com/jrhubott/music-assistant-frontend/commit/982409209ea10dcac2fa3748c24800b3676f5125))
- Show room correction in the playback details (#3711) ([d4e1cd4](https://github.com/jrhubott/music-assistant-frontend/commit/d4e1cd4097bbb5791b2a72e056293b0c96f33d20))
- Add a room correction page to the player settings (#3710) ([e635ecd](https://github.com/jrhubott/music-assistant-frontend/commit/e635ecd8c6a8eec74b00971653a7183247224440))

## 2.12.0.dev202612231715

Built 2026-12-23 17:25 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e032cc81da04e5403a95525ec9c49fbb36bad73f) (e032cc81d)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/c0e43a71093577eca4700d9be9a1f9694387f7c8) (c0e43a710)

### Server: 15 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/81edddc53e49...e032cc81da04))

- Suggest another AirPlay streaming mode for a speaker that does not follow the clock (#9266) ([a441dfd](https://github.com/jrhubott/music-assistant-server/commit/a441dfd0f3cff182a4da08e731c02fa4f29e9188))
- Write release announcements with Claude Opus 5.6 (#9279) ([b4984e1](https://github.com/jrhubott/music-assistant-server/commit/b4984e17ad107fad46d2e8d6233bf1b39cc0c028))
- Allow impersonation on the favorite commands (#9276) ([8cf9c32](https://github.com/jrhubott/music-assistant-server/commit/8cf9c32b76ea3d704df0557a2ba28b0022c6d920))
- Allow impersonation on the refresh item command (#9277) ([22da478](https://github.com/jrhubott/music-assistant-server/commit/22da47859077e743ab2aaecc91e60820346f019f))
- Let the troubleshooter help with Wi-Fi and firewall problems (#9270) ([d434990](https://github.com/jrhubott/music-assistant-server/commit/d4349906325f487250b299484d7030ae1bb8b662))
- Pick up new and changed .lrc lyrics files in Local files (#8903) ([a7c9e9c](https://github.com/jrhubott/music-assistant-server/commit/a7c9e9c835a14998d408699aa45a47238b4af003))
- Read AcoustID and every ISRC from local file tags (#8900) ([8f5a6a1](https://github.com/jrhubott/music-assistant-server/commit/8f5a6a1211d2f43a35e28cb1ac06144e5dde911e))
- Support Matroska audio files and read WMA tags in full (#8902) ([0fdc6f3](https://github.com/jrhubott/music-assistant-server/commit/0fdc6f3f98f13ce81cf9a64cb776cca7cddf9d31))
- Show the embedded cover of LibriVox and other Chapter and Verse audiobooks (#8901) ([9f22a8d](https://github.com/jrhubott/music-assistant-server/commit/9f22a8d32cccd1d6849f5ea60069c0165565759d))
- Let the troubleshooter switch a player to another output protocol (#9267) ([584fa21](https://github.com/jrhubott/music-assistant-server/commit/584fa218c2d87a5d8e9e472c84f92f7e67c4192a))
- Prepare Sonos speakers for queues that move between players (#9283) ([8998834](https://github.com/jrhubott/music-assistant-server/commit/899883458211a88ffdaa59a54a69f18873a5ebc6))
- Start Snapcast playback sooner after a stop or a move (#9278) ([ad4c68b](https://github.com/jrhubott/music-assistant-server/commit/ad4c68b8460506c722bc06a25022888f4556b4a3))
- Let the troubleshooter fix the address players use to reach Music Assistant (#9268) ([40adc15](https://github.com/jrhubott/music-assistant-server/commit/40adc15a590c351b9ce9ae2bf81124a1d7f3a12a))
- ⬆️ Update music-assistant-models to 1.1.272 (#9285) ([ec4d3c6](https://github.com/jrhubott/music-assistant-server/commit/ec4d3c62ea5202e68f44e3334565782f38c22cd1))
- ⬆️ Update music-assistant-frontend to 2.17.411 (#9284) ([11b7889](https://github.com/jrhubott/music-assistant-server/commit/11b7889faa13e3c77cd19de72293be6da3a4460c))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/8f42ec849ed7...c0e43a710935))

- Show a saved network fix in the troubleshooter as fixed (#3736) ([e3ae56f](https://github.com/jrhubott/music-assistant-frontend/commit/e3ae56f5c3184b53f92b90ed6cb59e06a33cc254))

## 2.12.0.dev202612230253

Built 2026-12-23 03:20 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/81edddc53e49628d86a6b6583b7eeff505e27716) (81edddc53)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/8f42ec849ed7fed8d38c88a20c63b7ffa72d35a4) (8f42ec849)

### Server: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/e511120278df...81edddc53e49))

- Leave AI Radio as it is upstream ([250f18a](https://github.com/jrhubott/music-assistant-server/commit/250f18ae69df09bc4f2d1d9b97ee961f3741e511))
- Play a spoken break once when the player asks for it early ([ed6a398](https://github.com/jrhubott/music-assistant-server/commit/ed6a3989b0a2944d2a9367f15df97a833b46e70f))
- Keep one volume level for a whole album the first time you play it (#9280) ([95fe104](https://github.com/jrhubott/music-assistant-server/commit/95fe1049afc1bde31916df5e3d5ea7e18df807b4))

### Frontend: 0 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/627d639d8dba...8f42ec849ed7))


## 2.12.0.dev202612230048

Built 2026-12-23 00:58 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e511120278df03db0c531dd039716fd99208a1f8) (e51112027)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/627d639d8dba369199187218097d3ab771b1d3a7) (627d639d8)

The plugins are no longer built in. The app installs each one that is set up from the Marketplace
by itself when it starts, and keeps its settings. That needs a connection to the internet.

### Server: no new commits

### Frontend: no new commits

## 2.12.0.dev202612222350

Built 2026-12-23 00:15 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e511120278df03db0c531dd039716fd99208a1f8) (e51112027)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/627d639d8dba369199187218097d3ab771b1d3a7) (627d639d8)
- plugins [`v0.4.0`](https://github.com/jrhubott/music-assistant-plugins/tree/565a786937c84aeaae151622e883ab130ca6619b) (565a78693)

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/0a6b0cc79773...e511120278df))

- Update airplay-cli to v0.5.32 (#9282) ([ea1b05c](https://github.com/jrhubott/music-assistant-server/commit/ea1b05cf838475c46e88e3342902d1bd29ac2bd9))
- Press play on a Sonos speaker to resume a stopped queue (#9237) ([56ebb6c](https://github.com/jrhubott/music-assistant-server/commit/56ebb6c8d970810d0e2c15260f2a58929fce3d01))

### Frontend: 0 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/b63fc38e51ae...627d639d8dba))


### Plugins: no new commits

## 2.12.0.dev202612222321

Built 2026-12-22 23:50 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/0a6b0cc79773df6700366be5c02a6737b24f5e58) (0a6b0cc79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b63fc38e51aed9174f6659a73428a92919974384) (b63fc38e5)
- plugins [`v0.4.0`](https://github.com/jrhubott/music-assistant-plugins/tree/565a786937c84aeaae151622e883ab130ca6619b) (565a78693)

### Server: no new commits

### Frontend: no new commits

### Plugins: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/d0ec03618057...565a786937c8))

- Add House Party (#2) ([565a786](https://github.com/jrhubott/music-assistant-plugins/commit/565a786937c84aeaae151622e883ab130ca6619b))

## 2.12.0.dev202612222205

Built 2026-12-22 22:29 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/0a6b0cc79773df6700366be5c02a6737b24f5e58) (0a6b0cc79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b63fc38e51aed9174f6659a73428a92919974384) (b63fc38e5)
- plugins [`v0.3.0`](https://github.com/jrhubott/music-assistant-plugins/tree/d0ec03618057a7d0669e599318a7204c4c2acf3a) (d0ec03618)

### Server: no new commits

### Frontend: no new commits

### Plugins: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/40f01f2ed593...d0ec03618057))

- Publish the song and the light show to MQTT ([d0ec036](https://github.com/jrhubott/music-assistant-plugins/commit/d0ec03618057a7d0669e599318a7204c4c2acf3a))
- Share the music with consoles and Home Assistant ([1e41a5a](https://github.com/jrhubott/music-assistant-plugins/commit/1e41a5a7f7871515500586aa57cee8d4d391dbd2))

## 2.12.0.dev202612222145

Built 2026-12-22 22:05 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/0a6b0cc79773df6700366be5c02a6737b24f5e58) (0a6b0cc79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b63fc38e51aed9174f6659a73428a92919974384) (b63fc38e5)
- plugins [`v0.2.0`](https://github.com/jrhubott/music-assistant-plugins/tree/40f01f2ed593be7174240967945668d7b2ca5e35) (40f01f2ed)

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/9762dfaa623b...0a6b0cc79773))

- Move the ElevenLabs provider to its own repository ([804138d](https://github.com/jrhubott/music-assistant-server/commit/804138dbdd38eb96e01777fe9b9acda66035d81a))
- Improve strict matching (#9256) ([e41006b](https://github.com/jrhubott/music-assistant-server/commit/e41006ba58ad1a4bd49971b97699863cda18b23f))

### Frontend: no new commits

### Plugins: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/044f6f937ec8...40f01f2ed593))

- Install every plugin into the server images ([40f01f2](https://github.com/jrhubott/music-assistant-plugins/commit/40f01f2ed593be7174240967945668d7b2ca5e35))
- Read E1.31 packets while sending them in the sequence test ([29ac70c](https://github.com/jrhubott/music-assistant-plugins/commit/29ac70c5d770ff188e11d424df8ffd1979861c80))
- Hold several plugins and add ElevenLabs text-to-speech ([3f53e46](https://github.com/jrhubott/music-assistant-plugins/commit/3f53e4698eb16feb187f1106f5b8c98169a12c35))

## 2.12.0.dev202612222124

Built 2026-12-22 21:44 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/0a6b0cc79773df6700366be5c02a6737b24f5e58) (0a6b0cc79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b63fc38e51aed9174f6659a73428a92919974384) (b63fc38e5)
- plugins [`v0.2.0`](https://github.com/jrhubott/music-assistant-plugins/tree/40f01f2ed593be7174240967945668d7b2ca5e35) (40f01f2ed)

### Server: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/9762dfaa623b...0a6b0cc79773))

- Move the ElevenLabs provider to its own repository ([804138d](https://github.com/jrhubott/music-assistant-server/commit/804138dbdd38eb96e01777fe9b9acda66035d81a))
- Improve strict matching (#9256) ([e41006b](https://github.com/jrhubott/music-assistant-server/commit/e41006ba58ad1a4bd49971b97699863cda18b23f))

### Frontend: no new commits

### Plugins: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-plugins/compare/044f6f937ec8...40f01f2ed593))

- Install every plugin into the server images ([40f01f2](https://github.com/jrhubott/music-assistant-plugins/commit/40f01f2ed593be7174240967945668d7b2ca5e35))
- Read E1.31 packets while sending them in the sequence test ([29ac70c](https://github.com/jrhubott/music-assistant-plugins/commit/29ac70c5d770ff188e11d424df8ffd1979861c80))
- Hold several plugins and add ElevenLabs text-to-speech ([3f53e46](https://github.com/jrhubott/music-assistant-plugins/commit/3f53e4698eb16feb187f1106f5b8c98169a12c35))

## 2.12.0.dev202612222030

Built 2026-12-22 20:47 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/9762dfaa623ba5ef196752a94d8f18fda45f3c71) (9762dfaa6)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b63fc38e51aed9174f6659a73428a92919974384) (b63fc38e5)
- Light Controller plugin [`v0.1.0`](https://github.com/jrhubott/light-controller/tree/044f6f937ec83d0a29c0cb1572a63a4816b109b0) (044f6f937)

### Server: 27 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/8796571f1c27...9762dfaa623b))

- Ask in the pull request form for the issue or request a change is for (#9272) ([88483f9](https://github.com/jrhubott/music-assistant-server/commit/88483f9f76eec340c4f81e164abcc6945f3006c9))
- Test the Sendspin leader hand-over with every kind of follower (#9274) ([6fad480](https://github.com/jrhubott/music-assistant-server/commit/6fad48003f83c91aaee3247ba13578917e3de496))
- Avoid track fade-outs when sampling CLAP windows (#9120) ([99a6e86](https://github.com/jrhubott/music-assistant-server/commit/99a6e86c44ff56d4a0d5052c89d597a82357b3ee))
- Normalize CLAP input windows to −26 LUFS for consistent sonic similarity (#9142) ([11bad8b](https://github.com/jrhubott/music-assistant-server/commit/11bad8bc13ad88d633e3b4e5e577bfb105530b7a))
- Keep the music playing without a gap when the leading speaker leaves a group (#9234) ([1727092](https://github.com/jrhubott/music-assistant-server/commit/1727092fba13e246ecd8b772517d89d238fbb2dd))
- Choose per player whether radio and live sources send track info too (#9271) ([f919114](https://github.com/jrhubott/music-assistant-server/commit/f919114b72a0dd38bb4330ea13f10a61786669b5))
- Play a stereo Sendspin speaker in stereo when it is combined with a subwoofer (#9262) ([986c414](https://github.com/jrhubott/music-assistant-server/commit/986c4142cbf42324a4754e12dc8269fd32f480bf))
- Follow Bot-MArley's repo to its new name (#9269) ([2736dc6](https://github.com/jrhubott/music-assistant-server/commit/2736dc642f8439a0696bcc5d26a81f93eb988e61))
- Point to the Apple Home speaker access setting when an AirPlay speaker refuses to connect (#9264) ([03411a6](https://github.com/jrhubott/music-assistant-server/commit/03411a608f379fdc8c8c5f90b0736ca965ea7bce))
- Spotify: Expose browse folders as Discover rows (#9124) ([f93056e](https://github.com/jrhubott/music-assistant-server/commit/f93056e07f7cc64425ede4b46748bb6fde5e93d1))
- Keep the last three log files instead of one (#9163) ([afe783f](https://github.com/jrhubott/music-assistant-server/commit/afe783fd0de4c3f51b422612e4e5da87cf8f9916))
- Update Yandex Station to v1.9.2 and bump ya-passport-auth to 2.3.0 for inline Yandex providers (#9141) ([094ae73](https://github.com/jrhubott/music-assistant-server/commit/094ae73623be2ad7f2e83ef3838eed762c320718))
- Alexa provider is deprecated. Switch to Alexa Devices from the Community Catalog (#9181) ([f273e7c](https://github.com/jrhubott/music-assistant-server/commit/f273e7cef756ed7981536c9921fa8a76c0dbd64f))
- TeddyCloud: option to skip the check of the SSL certificate (#9187) ([45951c2](https://github.com/jrhubott/music-assistant-server/commit/45951c2b5f1b69882b7ecb7c26409e78322803d3))
- Bump actions/create-github-app-token from 3.4.0 to 3.5.0 (#9236) ([0787bb4](https://github.com/jrhubott/music-assistant-server/commit/0787bb42b7dcca56693b99e3bc26f51388f8e851))
- Fix gaps between tracks on DLNA players (#9177) ([69c1615](https://github.com/jrhubott/music-assistant-server/commit/69c161528c3e36a246204b53fb8674424a0be97d))
- Don't replay a radio stream that ended on Sonos speakers (#9179) ([79fea67](https://github.com/jrhubott/music-assistant-server/commit/79fea67e65209f8b2d0b13cd7431a920255f8f12))
- Fix white noise on MPD players playing 24-bit uncompressed audio (#9222) ([04b5a41](https://github.com/jrhubott/music-assistant-server/commit/04b5a4151b5e6d1e65681d498e7e616db42a7d87))
- Keep radio song info updating on an AirPlay group after its leading speaker leaves (#9227) ([b84cb4d](https://github.com/jrhubott/music-assistant-server/commit/b84cb4d93896724ff3d582c056939bff23016342))
- Keep a Snapcast group's stream for the speakers that stay when their leader leaves (#9228) ([1ab552f](https://github.com/jrhubott/music-assistant-server/commit/1ab552fb19d09c21ef775f19ee76e2cf1ca53646))
- Show the right position at once when the leading speaker of a Sendspin group changes (#9229) ([169574c](https://github.com/jrhubott/music-assistant-server/commit/169574c0e57d45b3197802eb5174057259db5b25))
- Resume Spotify Connect after announcements (#9232) ([462b9fc](https://github.com/jrhubott/music-assistant-server/commit/462b9fc2b1928623f1f0f78de017f9d21256d1f0))
- Restore CodSpeed benchmarks on GitHub runners (#9233) ([1946417](https://github.com/jrhubott/music-assistant-server/commit/1946417122fd63105d8b3e0bc4002e893c8bca0b))
- Add an option to keep genres exactly as tagged (#9235) ([da0e9c0](https://github.com/jrhubott/music-assistant-server/commit/da0e9c0119c4d7c556c14d9cc233e8b20ab94e7f))
- Hand a group over in one place when its AirPlay leader loses its stream (#9243) ([43be180](https://github.com/jrhubott/music-assistant-server/commit/43be18097b36e3d24d8a89428c26696c6c727fd7))
- Play a Home Assistant TTS message once instead of as a radio station (#9178) ([5aa7d4e](https://github.com/jrhubott/music-assistant-server/commit/5aa7d4eba7eaa71db5d929290f8347dbbba46fa2))
- Pass enums as-is to config entries (#9246) ([e4ac0f3](https://github.com/jrhubott/music-assistant-server/commit/e4ac0f3a395e88a5e4f3d87b62cb597e0df4f600))

### Frontend: 14 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/b48f187e0e51...b63fc38e51ae))

- Add test ids to the move or join offer and the player bar's player button (#3740) ([1523fd9](https://github.com/jrhubott/music-assistant-frontend/commit/1523fd9a57235dc83201520cf70d079005b4050b))
- Replace provider settings warning and loading controls (#3698) ([086d235](https://github.com/jrhubott/music-assistant-frontend/commit/086d2353a95ca0b5e23e553f82ab7626b560b862))
- Ask in the pull request form for the issue or request a change is for (#3738) ([0c22b21](https://github.com/jrhubott/music-assistant-frontend/commit/0c22b21acd876eaae704c758d23bada9f2d1b5f8))
- Replace Vuetify components in genre management (#3699) ([fce8c86](https://github.com/jrhubott/music-assistant-frontend/commit/fce8c86dc53cbc11c2c24077e8b05789880e7ff3))
- Hide alias, merge and restore defaults while genres are kept exactly as tagged (#3708) ([5b763e5](https://github.com/jrhubott/music-assistant-frontend/commit/5b763e5ce4b2d68cc36c8ddda0e6b7e5155e4eb7))
- Add the album artists only filter to genre pages (#3724) ([3c121a7](https://github.com/jrhubott/music-assistant-frontend/commit/3c121a7cbb75eaae03932728de626d71b557700d))
- Keep the now playing artwork steady during AI Radio host breaks (#3727) ([1ba1f04](https://github.com/jrhubott/music-assistant-frontend/commit/1ba1f04d05b9385f455a880d0c893f14aed7b0bb))
- Show "Speaker" instead of "Center" when combining a speaker with a subwoofer (#3737) ([37d40e4](https://github.com/jrhubott/music-assistant-frontend/commit/37d40e4d21228faa4790edb7467e383886736361))
- Update Release Drafter to 8.0.0 (#3707) ([7721849](https://github.com/jrhubott/music-assistant-frontend/commit/7721849baddeab9067fe34bc91288adfb7ef4b4b))
- Fit the settings of a multi-channel player to a stereo speaker with a subwoofer (#3734) ([f8cdf3b](https://github.com/jrhubott/music-assistant-frontend/commit/f8cdf3b94b76b572e9bfbe9049b8a01080676fc5))
- Follow Bot-MArley's repo to its new name (#3735) ([beb651a](https://github.com/jrhubott/music-assistant-frontend/commit/beb651a62eff9f8ffb5facafeba8ee50bb330c94))
- Bump peter-evans/create-pull-request from 8.1.3 to 8.1.4 (#3729) ([b76d61f](https://github.com/jrhubott/music-assistant-frontend/commit/b76d61f8a7d0ce1a84a8907953adc837e1c3047f))
- Bump actions/create-github-app-token from 3.4.0 to 3.5.0 (#3728) ([e955c51](https://github.com/jrhubott/music-assistant-frontend/commit/e955c51e191fb2c15d99e9b263d37d749ede7460))
- Lokalise translations update (#3725) ([053c569](https://github.com/jrhubott/music-assistant-frontend/commit/053c569f727b27bd2bdab45059ac10db96b650a6))

## 2.12.0.dev202612220751

Built 2026-12-22 08:14 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/8796571f1c27e22622334ae704dc0de65ef55051) (8796571f1)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b48f187e0e51fa998c92be3900892b8a7e648159) (b48f187e0)

### Server: 7 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/716f379745e5...8796571f1c27))

- Name the Apple Music user as the owner of their own playlists ([599196b](https://github.com/jrhubott/music-assistant-server/commit/599196b5c5edb38e99e48571a73e799e38038582))
- ElevenLabs: default to Eleven v4 and leave out the settings it lacks ([4902045](https://github.com/jrhubott/music-assistant-server/commit/4902045baf679be3556fd43c12f71d6f17f73799))
- Use the album colors in Hue Awesome mode ([ab6a5f8](https://github.com/jrhubott/music-assistant-server/commit/ab6a5f831b6aa1ccd91633582751ebdb8603cb42))
- AI Radio: try out hosts, adjustable voice fades, party requests and delivery cues ([26632ee](https://github.com/jrhubott/music-assistant-server/commit/26632eeb8e138f950cd9c7d972d86547e60c1d9d))
- ElevenLabs: add voice style settings and delivery cues ([9d22be9](https://github.com/jrhubott/music-assistant-server/commit/9d22be94c858f48bd0a3328502f1a495bfca8de5))
- Lokalise translations update (#9248) ([0a358c2](https://github.com/jrhubott/music-assistant-server/commit/0a358c2ab992d4b934f4d97d64f3697fe690e9e3))
- ⬆️ Update music-assistant-frontend to 2.17.410 (#9247) ([e9bc3e4](https://github.com/jrhubott/music-assistant-server/commit/e9bc3e40998c4f7da0502b133919a265de53c33a))

### Frontend: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/1d90dce20a13...b48f187e0e51))

- Party: show reactions as images instead of text emojis ([3ea4af2](https://github.com/jrhubott/music-assistant-frontend/commit/3ea4af22d7fae1c02f5994f22aa371f8298d126f))
- Name the account in provider icon tooltips ([fa62d1a](https://github.com/jrhubott/music-assistant-frontend/commit/fa62d1a263cdd4ade883e5416e6f30093e24bcac))
- Party: keep the screen updating after a server restart ([d70d156](https://github.com/jrhubott/music-assistant-frontend/commit/d70d156f0e9ef9b58dfd8e666ceee46381844f0c))
- Disable settings whose dependency is itself disabled ([bd97fa2](https://github.com/jrhubott/music-assistant-frontend/commit/bd97fa2f6bbd83a995c924938f620c793d7132f8))
- AI Radio: try out a host or segment on the selected player ([e5190e2](https://github.com/jrhubott/music-assistant-frontend/commit/e5190e2c7ac0094949329bc9f9a3ede73b3b050f))

## 2.12.0.dev202612220730

Built 2026-12-22 07:50 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/8796571f1c27e22622334ae704dc0de65ef55051) (8796571f1)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b48f187e0e51fa998c92be3900892b8a7e648159) (b48f187e0)

### Server: 7 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/716f379745e5...8796571f1c27))

- Name the Apple Music user as the owner of their own playlists ([599196b](https://github.com/jrhubott/music-assistant-server/commit/599196b5c5edb38e99e48571a73e799e38038582))
- ElevenLabs: default to Eleven v4 and leave out the settings it lacks ([4902045](https://github.com/jrhubott/music-assistant-server/commit/4902045baf679be3556fd43c12f71d6f17f73799))
- Use the album colors in Hue Awesome mode ([ab6a5f8](https://github.com/jrhubott/music-assistant-server/commit/ab6a5f831b6aa1ccd91633582751ebdb8603cb42))
- AI Radio: try out hosts, adjustable voice fades, party requests and delivery cues ([26632ee](https://github.com/jrhubott/music-assistant-server/commit/26632eeb8e138f950cd9c7d972d86547e60c1d9d))
- ElevenLabs: add voice style settings and delivery cues ([9d22be9](https://github.com/jrhubott/music-assistant-server/commit/9d22be94c858f48bd0a3328502f1a495bfca8de5))
- Lokalise translations update (#9248) ([0a358c2](https://github.com/jrhubott/music-assistant-server/commit/0a358c2ab992d4b934f4d97d64f3697fe690e9e3))
- ⬆️ Update music-assistant-frontend to 2.17.410 (#9247) ([e9bc3e4](https://github.com/jrhubott/music-assistant-server/commit/e9bc3e40998c4f7da0502b133919a265de53c33a))

### Frontend: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/1d90dce20a13...b48f187e0e51))

- Party: show reactions as images instead of text emojis ([3ea4af2](https://github.com/jrhubott/music-assistant-frontend/commit/3ea4af22d7fae1c02f5994f22aa371f8298d126f))
- Name the account in provider icon tooltips ([fa62d1a](https://github.com/jrhubott/music-assistant-frontend/commit/fa62d1a263cdd4ade883e5416e6f30093e24bcac))
- Party: keep the screen updating after a server restart ([d70d156](https://github.com/jrhubott/music-assistant-frontend/commit/d70d156f0e9ef9b58dfd8e666ceee46381844f0c))
- Disable settings whose dependency is itself disabled ([bd97fa2](https://github.com/jrhubott/music-assistant-frontend/commit/bd97fa2f6bbd83a995c924938f620c793d7132f8))
- AI Radio: try out a host or segment on the selected player ([e5190e2](https://github.com/jrhubott/music-assistant-frontend/commit/e5190e2c7ac0094949329bc9f9a3ede73b3b050f))

## 2.12.0.dev202612220341

Built 2026-12-22 03:50 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/716f379745e5a1f621f60e0bcf9480fde91c2e7d) (716f37974)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/1d90dce20a132bd3395745e9a191935a0f539720) (1d90dce20)

### Server: 28 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/f48b93c7eec5...716f379745e5))

- Add ElevenLabs text-to-speech provider ([6db55d5](https://github.com/jrhubott/music-assistant-server/commit/6db55d5e1bd7b6761d07182b5d7671f45ec40309))
- Let Awesome mode follow the style of each song ([983fac9](https://github.com/jrhubott/music-assistant-server/commit/983fac9d5c4cfd68d2794aa9105be508d60c3b52))
- Add color discipline and song handoff to Hue Party Auto ([b7fb4dc](https://github.com/jrhubott/music-assistant-server/commit/b7fb4dc0dd430de72e0d55b5035ddaca5948ea8b))
- Add a song-aware light show to Hue Party Auto ([2da7279](https://github.com/jrhubott/music-assistant-server/commit/2da7279c1bf84f33c69c30b9edd1c0decd86616d))
- AI Radio: blend the host with the songs like a radio DJ ([734eb68](https://github.com/jrhubott/music-assistant-server/commit/734eb68c2c34e5e1e88596eb69e76c87647774e4))
- Keep enum config defaults as enums in the streams settings (#9245) ([8e954c8](https://github.com/jrhubott/music-assistant-server/commit/8e954c86001683c2516ba3541408236796672372))
- Let party guests use reactions, host mode and guest tokens again ([825241c](https://github.com/jrhubott/music-assistant-server/commit/825241cdc694dc765aa78b041c477b00a3da425e))
- ⬆️ Update music-assistant-models to 1.1.271 (#9242) ([23f9f8f](https://github.com/jrhubott/music-assistant-server/commit/23f9f8fd4f6f944e210ed61a199dc673b84d19e5))
- Party: add guest Wi-Fi settings for a QR code on the party screen ([e7d34f2](https://github.com/jrhubott/music-assistant-server/commit/e7d34f24aa5c19091bac15c33e9800884ed892ae))
- Sync Hue lamps on Zigbee2MQTT without a Hue bridge (#8555) ([5074526](https://github.com/jrhubott/music-assistant-server/commit/5074526f9eb99988aef125337021492cefd58243))
- Add a DSP Loudness filter that follows the player's volume (#8355) ([b05a35e](https://github.com/jrhubott/music-assistant-server/commit/b05a35eb1d7dd80e62fd3a3f557cbf4d1d424530))
- Tell clients when a DSP change is heard (#8354) ([38a0e49](https://github.com/jrhubott/music-assistant-server/commit/38a0e491193368146614a3a754de54899c4bb77b))
- Play DSP changes on Sendspin without restarting the group (#8353) ([99e5f97](https://github.com/jrhubott/music-assistant-server/commit/99e5f977b6d87f97680c67f53e9f9231255e5c15))
- Play DSP changes without restarting the stream (#8352) ([90e3155](https://github.com/jrhubott/music-assistant-server/commit/90e3155825e7dcd4cda9bb174da13a369f22ef73))
- Restart playback once for DSP changes made during a restart (#8351) ([8165d20](https://github.com/jrhubott/music-assistant-server/commit/8165d202b26be069759ad9d60529d9ce89d199ba))
- Fix DSP Convolution filter level changing with the stream's sample rate (#8348) ([4aa370c](https://github.com/jrhubott/music-assistant-server/commit/4aa370cb0ab87e8ed20479d5e29de1d3bee9c8cd))
- Add a Safety Limiter to every DSP config by default (#8350) ([f800377](https://github.com/jrhubott/music-assistant-server/commit/f800377c9ed46dc37d008e17e6cd61d8fa415c4f))
- Turn the DSP input and output gains into Gain filters (#8349) ([0c3e2a4](https://github.com/jrhubott/music-assistant-server/commit/0c3e2a47fbc6b1431ff5e5966f670b9493730e7f))
- Add an API command that returns the DSP configs of all players (#9202) ([23256b6](https://github.com/jrhubott/music-assistant-server/commit/23256b6e2b1da28ae1a44714913416df1d9797c2))
- Credit Lokalise in the README (#9231) ([a816da6](https://github.com/jrhubott/music-assistant-server/commit/a816da602c10623d0b568d35e34d775566ab3632))
- Give each Pandora instance its own HTTP session (#9206) ([61b087e](https://github.com/jrhubott/music-assistant-server/commit/61b087ee8a69aa6cd1aec300aa3b03314264964b))
- Open Home Assistant on a public URL for a sign-in from the External URL (#9221) ([7a71475](https://github.com/jrhubott/music-assistant-server/commit/7a71475e7a7f548855df7841a33ad2f41309e2f5))
- Reduce setup time for remote connections (#9225) ([5f2bc67](https://github.com/jrhubott/music-assistant-server/commit/5f2bc6729cbe61380e31a498485338e71ee2ae20))
- Fix flaky Soloist diagnostics test (#9224) ([3838078](https://github.com/jrhubott/music-assistant-server/commit/38380782da03478c8d0a7a3ddda38d04a3ec7eb5))
- Keep a speaker group playing when the AirPlay speaker leading it fails (#9216) ([bfd81ed](https://github.com/jrhubott/music-assistant-server/commit/bfd81ede44e0a48f2b9ef6e4bbf8da2b88505b0f))
- Pace only the live sources that can run ahead of playback (#9217) ([e1cd99e](https://github.com/jrhubott/music-assistant-server/commit/e1cd99e8b3bc7c46997a4b1e827b7fe311a1be59))
- Bump aioslimproto from 3.6.14 to 3.7.0 in the music-assistant-libs group across 1 directory (#9193) ([e73a594](https://github.com/jrhubott/music-assistant-server/commit/e73a5941e395aca5e1256225ef07faced0dd1cc5))
- Update airplay-cli to v0.5.31 (#9223) ([b9d1f6b](https://github.com/jrhubott/music-assistant-server/commit/b9d1f6b142cd15cc0363930421fc60a60d908a70))

### Frontend: 10 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/30ba0d310be4...1d90dce20a13))

- Party: reload the screen after a server update and swap the party name ([ecc73ff](https://github.com/jrhubott/music-assistant-frontend/commit/ecc73ff02267ff8e0fd40faf13fb952a96a2a167))
- Party: show a guest Wi-Fi QR code on the party screen ([d3b4a5a](https://github.com/jrhubott/music-assistant-frontend/commit/d3b4a5a9182e28ab1e62ea92a14d81ff5e89946c))
- Add a loudness filter to the DSP settings (#3670) ([6503352](https://github.com/jrhubott/music-assistant-frontend/commit/65033527ef9de7214662a1bbc52a6a1f41dd428e))
- Send DSP changes while a slider moves and show when they apply (#3669) ([61685a9](https://github.com/jrhubott/music-assistant-frontend/commit/61685a950a422abaee00475865607ca5bdd858a5))
- Remove the DSP input and output gain stages (#3668) ([543ac20](https://github.com/jrhubott/music-assistant-frontend/commit/543ac20113ccf76bb101941b4bd411b3f92234cb))
- Open Music Assistant faster from Home Assistant (#3703) ([61bf68a](https://github.com/jrhubott/music-assistant-frontend/commit/61bf68a569dc0b791f4c0640d89305ea23a742dc))
- Show the player a live source belongs to in Browse (#3700) ([3f2982f](https://github.com/jrhubott/music-assistant-frontend/commit/3f2982f012b552b1481cfb7807c2cedbd5842d3c))
- Skip a redundant account lookup at sign-in (#3706) ([5077814](https://github.com/jrhubott/music-assistant-frontend/commit/5077814568c0afef210016e0abdec0299cc5d801))
- Start remote connections while the web app loads (#3704) ([b574f99](https://github.com/jrhubott/music-assistant-frontend/commit/b574f998decbe28c2feb59a368228778e9586560))
- Show Discover rows without waiting for listening history (#3705) ([d308ab3](https://github.com/jrhubott/music-assistant-frontend/commit/d308ab3aad126b3eeee276fbfd9b5bbc0f326fcc))

## 2.12.0.dev202612211754

Built 2026-12-21 18:05 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/f48b93c7eec545cccfabd81c165999f38ee204e0) (f48b93c7e)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/30ba0d310be48a648dc8cc3f405a1c8e046c0233) (30ba0d310)

### Server: 30 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/e68f811677f3...f48b93c7eec5))

- Fix YouTube Music Fast stream profile not starting tracks (#9208) ([a707524](https://github.com/jrhubott/music-assistant-server/commit/a7075244f3ed45b08331784e75bb664093f902c2))
- Show the newest Nugs.net shows first on an artist page (#9209) ([0b51893](https://github.com/jrhubott/music-assistant-server/commit/0b518932369b695dbe1ffdfbaec401c8290c5fa1))
- Only follow stream URLs from radio playlists and keep URL inputs off local protocols (#9218) ([026630c](https://github.com/jrhubott/music-assistant-server/commit/026630cbd0d7af51b3680541b83ca6830320df21))
- Show SiriusXM live song titles when the song actually plays (#9073) ([5fafc21](https://github.com/jrhubott/music-assistant-server/commit/5fafc215087b44497a32298c31e5ed3e99ae2d52))
- Play from another source when the Plex server is offline (#9219) ([11a8dca](https://github.com/jrhubott/music-assistant-server/commit/11a8dca52afdb2c30e355c20622876b7bfb8ce3a))
- ⬆️ Update music-assistant-models to 1.1.270 (#9220) ([1fb59b0](https://github.com/jrhubott/music-assistant-server/commit/1fb59b0fa0c8a0517f09763f14b7ab9a870acbc6))
- Improve Smart Fades timing around vocals, beats and bass (#9126) ([2d52f16](https://github.com/jrhubott/music-assistant-server/commit/2d52f169a1cc106cd905750c91b6587009f61632))
- Bump async-upnp-client from 0.49.1 to 0.49.2 (#9196) ([0eeab3b](https://github.com/jrhubott/music-assistant-server/commit/0eeab3b5e200cd7b1ff2fab7d15b11a9e9f66cb3))
- Bump pyyaml from 6.0.3 to 6.0.5 (#9194) ([9fad446](https://github.com/jrhubott/music-assistant-server/commit/9fad446ca53e9b466a366c9f7f00349f21f788c9))
- Fix Local files sync failing after a folder is moved or renamed (#9207) ([cf54427](https://github.com/jrhubott/music-assistant-server/commit/cf5442751abe587bd4226f5d3aec8110683ce1c4))
- Remove the obsolete Bose SoundTouch preset migration (#9215) ([11603b5](https://github.com/jrhubott/music-assistant-server/commit/11603b5413f7e1461d3db1afd7313623e2bb1c85))
- Apply dashboard settings to dashboards opened by URL (#9214) ([362198d](https://github.com/jrhubott/music-assistant-server/commit/362198db61c510e3f04eff11073ebea95b42c141))
- Let live announcements register their own remote access channel (#9154) ([b597ff5](https://github.com/jrhubott/music-assistant-server/commit/b597ff5b6669946b91fb602de90d4e5ad02440ed))
- Skip untitled YouTube Music home sections in recommendations (#9205) ([ce748a2](https://github.com/jrhubott/music-assistant-server/commit/ce748a28abd051dcd126dfad3e8f46157b929ca2))
- Let AI Radio segments play less often than once an hour (#9211) ([d358455](https://github.com/jrhubott/music-assistant-server/commit/d358455f328378d6b596ddb9d704583e86ed29f2))
- Keep Smart Fades from ending a blend one bar early (#9213) ([d29bdcd](https://github.com/jrhubott/music-assistant-server/commit/d29bdcd43b6f6c7ce64e758cacc6909112738042))
- Install aiolibdatachannel from PyPI instead of building our fork (#9212) ([2e2cad1](https://github.com/jrhubott/music-assistant-server/commit/2e2cad1d814434af1a0aebfcee22fa2802ca5777))
- Keep PR labels a maintainer set by hand (#9210) ([06f5cad](https://github.com/jrhubott/music-assistant-server/commit/06f5cad59f46ce7f913765b29d7a57ac9aeafa4b))
- Fix flaky Spotify provider proxy test on busy CI runners (#9203) ([09cf1dc](https://github.com/jrhubott/music-assistant-server/commit/09cf1dcb7a3ba68a819b3112b73252f6422d4b13))
- ⬆️ Update music-assistant-frontend to 2.17.409 (#9201) ([d37a863](https://github.com/jrhubott/music-assistant-server/commit/d37a863e0ed5043a522fc12d75ebe9b9a24695b8))
- ⬆️ Update base image to 1.7.5 (#9200) ([34af6d6](https://github.com/jrhubott/music-assistant-server/commit/34af6d600d1dcd26a7acf3a8ac1188f93f224ddf))
- Offer the tuner as the input a MusicCast zone switches to (#9189) ([46c27c5](https://github.com/jrhubott/music-assistant-server/commit/46c27c58dae850835a8b8f20b3e5bbc780afd979))
- Mark DRM protected SoundCloud tracks unavailable (#9192) ([5c11f38](https://github.com/jrhubott/music-assistant-server/commit/5c11f38ad08f82fcb7cc17e231d580971d3a10e0))
- Free AmpliPi sources held by idle rooms when another room needs one (#9198) ([e8eea9f](https://github.com/jrhubott/music-assistant-server/commit/e8eea9f18fdeff3bf26fdd1aa63ba03889405885))
- Add tests for the MusicCast player provider (#9190) ([5f3378f](https://github.com/jrhubott/music-assistant-server/commit/5f3378fb56fa12f673eba6941b8c159e42fc583c))
- Keep a group together when its leader is unchecked in the member list (#9186) ([994933f](https://github.com/jrhubott/music-assistant-server/commit/994933fb5afab9d0585e41cb83b5d9a45d9ab7e3))
- Selecting another speaker's queue as a source moves the music over (#9185) ([1ad54f6](https://github.com/jrhubott/music-assistant-server/commit/1ad54f637c672b4a00fcea095df5a94b2ace0ee8))
- Fix the fanart.tv personal API key being ignored (#9184) ([e747f77](https://github.com/jrhubott/music-assistant-server/commit/e747f7794d5eddcaa092a269d924559b5dc781d0))
- Keep syncing Spotify playlists when the shared app is rate limited (#9182) ([466a05f](https://github.com/jrhubott/music-assistant-server/commit/466a05f6be2be52203cce0ed3eacc369beceea0d))
- Moving music to another speaker moves the queue itself (#9180) ([5a49eed](https://github.com/jrhubott/music-assistant-server/commit/5a49eedc6633fa47107350dbc8e73bc2ba42114e))

### Frontend: 4 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/da06f7bd864b...30ba0d310be4))

- Fix squeezed DSP sliders on phones and in narrow windows (#3683) ([44fbba0](https://github.com/jrhubott/music-assistant-frontend/commit/44fbba09f914340ef9806824e77174a906116edf))
- Fix AI Radio "every N minutes" falling back to 60 after a save (#3701) ([bb6b22d](https://github.com/jrhubott/music-assistant-frontend/commit/bb6b22d9e56577a8be3bc6d97054ecc5c0f46b2b))
- Switch to the speaker that got the queue when you take the leader out of a stopped group (#3696) ([4842dab](https://github.com/jrhubott/music-assistant-frontend/commit/4842dab06715526c4961fffe42d29126f4c0dedb))
- Migrate Remote Access settings to shadcn-vue (#3690) ([a1a2c1f](https://github.com/jrhubott/music-assistant-frontend/commit/a1a2c1f082d24a8fee1d7a987ce409c9942e7793))

## 2.12.0.dev202612201926

Built 2026-12-20 19:48 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e68f811677f36ffc2169b11b64b0d9a99154da49) (e68f81167)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/da06f7bd864baeb8aa4e0cf135b5c12f9f0a2bef) (da06f7bd8)

### Server: no new commits

### Frontend: 48 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/9f596526ea99...da06f7bd864b))

- Properly categorize wma lossless codec and source quality priority (#3692) ([99d4dda](https://github.com/jrhubott/music-assistant-frontend/commit/99d4dda6814391a22b42ae2802ad9775ef047f12))
- Show every editable playlist in the Add to playlist dialog (#3684) ([ba99c21](https://github.com/jrhubott/music-assistant-frontend/commit/ba99c215c79b944158706325858c3352a9a6c256))
- Keep your place in a list after using a row's menu (#3686) ([da6a068](https://github.com/jrhubott/music-assistant-frontend/commit/da6a06857f1bccf45a950d99ecd620ce39b9b614))
- Retire the ListItem and Button wrappers (#3665) ([2570214](https://github.com/jrhubott/music-assistant-frontend/commit/25702147421ffc53db423173889d7df0ad74cd1a))
- Show the MilkDrop visualizer over remote access (#3682) ([08df8b0](https://github.com/jrhubott/music-assistant-frontend/commit/08df8b08c7ef490081b7fbdac75492655522366b))
- Update the setup wizard hints now that Spotify Connect and AirPlay Receiver ask for speakers (#3681) ([70a75ae](https://github.com/jrhubott/music-assistant-frontend/commit/70a75ae7e37ffa8982bf26458b51c1d1c06ceebb))
- Make the player, track and artist in the move or join offer clickable (#3679) ([b1c8101](https://github.com/jrhubott/music-assistant-frontend/commit/b1c8101173f7c44e181a3399f2e7dba679ac9998))
- Show MilkDrop on cast dashboards and configure dashboards in your profile (#2617) ([7a16424](https://github.com/jrhubott/music-assistant-frontend/commit/7a16424ab7298c684aaf35a5eef75d641b703424))
- Use lucide icons in player and queue menus (#3667) ([2d98020](https://github.com/jrhubott/music-assistant-frontend/commit/2d98020b90ddee69fc270e5ab27e79e088501aa0))
- Share the slide dots of the catalog top pick (#3676) ([b75c2bb](https://github.com/jrhubott/music-assistant-frontend/commit/b75c2bbbd171a0cae5a24ddb29468410d70b6424))
- Stop logging a remote mode timeout after the service worker answered (#3674) ([1d9768b](https://github.com/jrhubott/music-assistant-frontend/commit/1d9768b98f2d1598b48cf1d35a288ae0a62589e2))
- Stop showing Reconnecting on a normal load from the Home Assistant sidebar (#3673) ([37c8d6a](https://github.com/jrhubott/music-assistant-frontend/commit/37c8d6a1b3a5ce4a45496a3f2bf0e481838298c4))
- Centre the playing icon in the audiobook chapter list (#3675) ([f90e880](https://github.com/jrhubott/music-assistant-frontend/commit/f90e880b4a0f9714466de8af5aa8bfc003d0ef51))
- Mark hidden players in the Players settings and hide or show them from the menu (#3672) ([e3ed0d4](https://github.com/jrhubott/music-assistant-frontend/commit/e3ed0d4fbdcd1f77a64f14e903e10792fa94e022))
- Keep the music playing without asking when a playing speaker leaves its group (#3666) ([28ffdca](https://github.com/jrhubott/music-assistant-frontend/commit/28ffdca4a655fb7151c12b3d341fb343552df57d))
- Switch to the remaining speaker at once when you take the selected one out of its group (#3663) ([1d9a47d](https://github.com/jrhubott/music-assistant-frontend/commit/1d9a47dabb461fd62a64d6bfaf732dfece78f577))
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
- …and more, see the compare link

## 2.12.0.dev202612201820

Built 2026-12-20 18:46 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e68f811677f36ffc2169b11b64b0d9a99154da49) (e68f81167)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/9f596526ea9972df5b2621542e8abb560358a34e) (9f596526e)

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/fbd1bb73ec04...9f596526ea99))

- Add a queue-all button to the artist Top tracks row ([2478e3d](https://github.com/jrhubott/music-assistant-frontend/commit/2478e3dcc38b0d298d17e95d8a55e759d5b1f2ad))

## 2.12.0.dev202612201231

Built 2026-12-20 12:48 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e68f811677f36ffc2169b11b64b0d9a99154da49) (e68f81167)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 6 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/f5f783a60a5e...e68f811677f3))

- Play the playlists of a MusicMe library account (#9183) ([3695229](https://github.com/jrhubott/music-assistant-server/commit/3695229805306747aa42afc0a4e76647716b2142))
- Fix some Sounds episode numbering bugs (#9171) ([9765f14](https://github.com/jrhubott/music-assistant-server/commit/9765f14bf244ca2f9860d61e70fa6159e6f03411))
- Play commands stay on the speaker they were sent to (#9176) ([f255e18](https://github.com/jrhubott/music-assistant-server/commit/f255e18a39fec32eb9cb5554e2a7488c343dfd87))
- Start a track added to a cleared queue from its beginning (#9173) ([77cb818](https://github.com/jrhubott/music-assistant-server/commit/77cb818b8f6f78f1323feacde16025acce9df1cc))
- Snapcast: play a queue with the settings of the speaker that plays it (#9175) ([74413dd](https://github.com/jrhubott/music-assistant-server/commit/74413dd49c48c194fa426a2be9680922d03686d8))
- Music Quiz: restore the venue's own music on the venue's player (#9174) ([cca939c](https://github.com/jrhubott/music-assistant-server/commit/cca939c1be957b03440d98a22bcc5dcf8afc2627))

### Frontend: no new commits

## 2.12.0.dev202612192026

Built 2026-12-19 20:51 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/f5f783a60a5e165a9fc0526b68b4058b59a106f3) (f5f783a60)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 106 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/83b25f897c99...f5f783a60a5e))

- Give every queue an id of its own (#9159) ([6ab0a39](https://github.com/jrhubott/music-assistant-server/commit/6ab0a39f04a01cbd0123a621e4ceebca1f6fbd2a))
- Show Speaker A/B and other receiver settings for MusicCast receivers (#9166) ([cf0afb1](https://github.com/jrhubott/music-assistant-server/commit/cf0afb176e348393bd74d3c93985c3c224a304a5))
- BookOrbit: support optional API key authentication (#9082) ([fd260af](https://github.com/jrhubott/music-assistant-server/commit/fd260af357fbe90833c477daf214b2baf54575a5))
- Show the audio input format and Surround AI of MusicCast receivers (#9167) ([a33018f](https://github.com/jrhubott/music-assistant-server/commit/a33018fbe0c3c3395b4dfc8ed139777742c9f9df))
- Deezer: create playlists as private (#9168) ([daecbce](https://github.com/jrhubott/music-assistant-server/commit/daecbce896c655f2bade9c4fca58e579d6006851))
- Rebuild the base images every week when Python or Debian has updates (#8973) ([e57ec8e](https://github.com/jrhubott/music-assistant-server/commit/e57ec8e954828f03feb921a6ea6180759cebc85b))
- ⬆️ Update music-assistant-models to 1.1.269 (#9164) ([a6e0b95](https://github.com/jrhubott/music-assistant-server/commit/a6e0b954de5705463471e300f9acb582866e6319))
- ⬆️ Update music-assistant-frontend to 2.17.408 (#9161) ([1e07600](https://github.com/jrhubott/music-assistant-server/commit/1e07600faa78013916f5d0011080540c1972b8df))
- Clear the Sendspin cover when the next image can't be decoded (#9035) ([fe6e525](https://github.com/jrhubott/music-assistant-server/commit/fe6e52536a1713d0c4e61ac97831ae69058843df))
- Keep the MusicBrainz linking tests off the network (#9158) ([bf9611b](https://github.com/jrhubott/music-assistant-server/commit/bf9611b8f9422c04a2c5466f1db7e4c3c58e4204))
- Make the tests ready for queues with an id of their own (#9155) ([57a2dbb](https://github.com/jrhubott/music-assistant-server/commit/57a2dbbb53953129e658a29fe94d8d2b875c4504))
- Keep the same recording on two discs as two tracks during a library scan (#9156) ([0ff3557](https://github.com/jrhubott/music-assistant-server/commit/0ff3557754c0968975054bcb91931eacae9cb629))
- Play ambient sounds endlessly instead of repeating a 30 second clip (#9144) ([07a3d8d](https://github.com/jrhubott/music-assistant-server/commit/07a3d8d01d80bb815fd1aa58d7c93975e23847ab))
- Fix radio stopping after about 10 minutes on Fully Kiosk (#9150) ([af9f02b](https://github.com/jrhubott/music-assistant-server/commit/af9f02b2d0a83529659e914fd1935286d77af03f))
- Stop listing screen-only Sendspin devices as audio outputs (#9148) ([a8bf009](https://github.com/jrhubott/music-assistant-server/commit/a8bf00981d139964c7658498a08ca72bde58cec0))
- Keep a player's own queue as its active source under the queue's id (#9091) ([a7fce26](https://github.com/jrhubott/music-assistant-server/commit/a7fce26b05327f95005e23629fe69f3e5da2db41))
- Add a troubleshooter card for players that play nothing or only noise (#9151) ([7e6a5bd](https://github.com/jrhubott/music-assistant-server/commit/7e6a5bda1dc06552586124f96712f1af8a2929f2))
- Keep playback responsive while scanning large local music libraries (#9152) ([d3deb49](https://github.com/jrhubott/music-assistant-server/commit/d3deb49f159f54ab5c810e5a89f4e445f8945325))
- Document how to check library query performance (#9153) ([793717a](https://github.com/jrhubott/music-assistant-server/commit/793717a3f8d86c347ca61eab81b59011fc5cb8f6))
- TeddyCloud: sign in when the web login is turned on (#9069) ([0d07ca8](https://github.com/jrhubott/music-assistant-server/commit/0d07ca80707d760c559b6e7b9e2ee4505d5c9f17))
- Migrate SiriusXM favorites saved before the aiosxm swap (#9096) ([5d6f038](https://github.com/jrhubott/music-assistant-server/commit/5d6f038bc4c2aa2891a816aa8bcd28928f3f6bcd))
- Fix MusicMe sign-in (#9145) ([0b99c39](https://github.com/jrhubott/music-assistant-server/commit/0b99c396afc556097e418fca1349dd92e86e69fa))
- Ignore album playlists in top-level album folders (#9147) ([2a1cd21](https://github.com/jrhubott/music-assistant-server/commit/2a1cd21adb375c980206e879523b2a8bcb23b9fd))
- Let the Pocket Casts Up Next and other special folders be played from the UI (#9149) ([4f044ff](https://github.com/jrhubott/music-assistant-server/commit/4f044ffb00690f495ba4518b94666d6733bf34e5))
- Fix Music Quiz games that can't start with music not shared with guests (#9143) ([ebeb24b](https://github.com/jrhubott/music-assistant-server/commit/ebeb24b65a058afd6fbbbc25e4d34100ea21b6bb))
- Stop streaming when the last speaker leaves a playing group (#9133) ([513955d](https://github.com/jrhubott/music-assistant-server/commit/513955dea06516152324dd728b321f071a2391e0))
- Fix dropouts on HLS radio stations that deliver their audio slowly (#9138) ([f8a9425](https://github.com/jrhubott/music-assistant-server/commit/f8a942594f1cc5f494ed27cf08712f27f1ab7853))
- Fix slow album pages for users with many favorites (#9139) ([9c3544a](https://github.com/jrhubott/music-assistant-server/commit/9c3544a6a29d1b31bbabc698490b369f8e2c1d7b))
- Fix DLNA players refusing to play uncompressed audio (#9135) ([68997fb](https://github.com/jrhubott/music-assistant-server/commit/68997fb7c62808a549988ba03a2768453049ef2e))
- Treat station logos Pillow can't decode as missing artwork (#9137) ([4163e93](https://github.com/jrhubott/music-assistant-server/commit/4163e9372a6f99310be2d7ea63cdf6c908abedef))
- Add the 24-bit setting to HomePod stereo pairs and home theater sets (#9129) ([3971478](https://github.com/jrhubott/music-assistant-server/commit/39714782c60f5418e0cca0f9596895e0d3277997))
- Start the repeat of a resumed track from its beginning on Sonos (#9132) ([1c9c948](https://github.com/jrhubott/music-assistant-server/commit/1c9c948a61a9d3d8982e09039b9b1fbbec8bc9d0))
- Let MilkDrop register its relay for remote access (#9131) ([7ef8519](https://github.com/jrhubott/music-assistant-server/commit/7ef85199be62e04fde14fe5fe2dbfafcb6690f40))
- Speed up Smart Fades beat analysis by running Beat This in FP32 (#9130) ([b85241d](https://github.com/jrhubott/music-assistant-server/commit/b85241d2dd89f69313b719b2b1d7ff8c0f29826d))
- Bump peter-evans/create-pull-request from 8.1.3 to 8.1.4 (#9095) ([189d723](https://github.com/jrhubott/music-assistant-server/commit/189d7237827b99e92a50a925751995a48f659677))
- Raumfeld: absorb a room's renderer that returned under a new id (#9085) ([9dd83dd](https://github.com/jrhubott/music-assistant-server/commit/9dd83dd76acfefed6005746fa32d6e2293b2b4d7))
- Update the Spotify Soloist engine right away when it is still on version 1 (#9134) ([59c86d6](https://github.com/jrhubott/music-assistant-server/commit/59c86d6be6a1736f118ceff7bb9ca18ce091851b))
- Fix iHeartRadio station title showing the raw now playing cart (#9092) ([127d626](https://github.com/jrhubott/music-assistant-server/commit/127d626931647308b386b76e64d4ae9748aeb462))
- Fix Plex login for an owned server that plex.tv lists as a sync device (#9128) ([41cdc0e](https://github.com/jrhubott/music-assistant-server/commit/41cdc0efa95ed9dc57dbf4cf16a9737f2fdfc760))
- Fix tracks playing twice on some DLNA renderers (#9113) ([02c68ca](https://github.com/jrhubott/music-assistant-server/commit/02c68caa51ed6ae7af047a559b8fbdd4f456e2f5))
- …and more, see the compare link

### Frontend: no new commits

## 2.11.0.dev202612162142

Built 2026-12-16 21:59 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/83b25f897c9990fcc9df8e0e387aceb415257ee7) (83b25f897)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 16 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/270f1224a4b6...83b25f897c99))

- Fix "(Unknown Album)" in Open Subsonic track titles (#9051) ([ca7a75e](https://github.com/jrhubott/music-assistant-server/commit/ca7a75e02e55ec93326275a918dffd6ae552e85e))
- Read the provider proxy's token refusals by their reason code (#9030) ([dc1ebc7](https://github.com/jrhubott/music-assistant-server/commit/dc1ebc7485251b7b72ceaa2a2f9fefecca70369e))
- Keep the provider proxy's aggregates on when it refuses one item (#9045) ([9570b05](https://github.com/jrhubott/music-assistant-server/commit/9570b05935240c43d35eb9b152175b276fee8afa))
- Keep a Sendspin speaker's own output delay when it connects (#9048) ([7421735](https://github.com/jrhubott/music-assistant-server/commit/74217357d8170bd83b45d8f71ed71bf3745e1a78))
- ⬆️ Update music-assistant-frontend to 2.17.404 (#9049) ([88a6f20](https://github.com/jrhubott/music-assistant-server/commit/88a6f209a8fff71b1d4ce36b0d263603743f9e2b))
- Stop a Sendspin track change from replacing another group's music (#9043) ([68f2c73](https://github.com/jrhubott/music-assistant-server/commit/68f2c73241a3c2b82127781acfafc6c81f74e675))
- Fix the last lines of a process log getting lost after it exits (#9042) ([b55d3c0](https://github.com/jrhubott/music-assistant-server/commit/b55d3c00f7e2bb31c056b53a8c1e0220115f421b))
- Fix the end of playback being cut off on some Sendspin speakers (#9044) ([168ba1f](https://github.com/jrhubott/music-assistant-server/commit/168ba1f1e8ce1e141d14820e9d9062f51d339a80))
- Keep 44.1 kHz Qobuz songs playable in migrated playlists (#8905) ([702d339](https://github.com/jrhubott/music-assistant-server/commit/702d33945a2ef52bbe6a11ada43dfaaf3667e082))
- Keep combined Sendspin speakers muted after a volume change (#9041) ([92431c0](https://github.com/jrhubott/music-assistant-server/commit/92431c0af3b0f67166d08260276b0d1921d5371c))
- Move the AirPlay write buffer setting into the ffmpeg helper (#9027) ([8faa2fa](https://github.com/jrhubott/music-assistant-server/commit/8faa2fab4b3ecde5ac9ca1702599a6890fb26cfd))
- Move KION Music to the community catalog (#9038) ([f92ba9c](https://github.com/jrhubott/music-assistant-server/commit/f92ba9c05674d3c602892888b8698252cbe330a5))
- Stop a group from taking back a speaker that left it by itself (#9026) ([e330505](https://github.com/jrhubott/music-assistant-server/commit/e33050528a646e811f488ecf970b1d44c79d1b6a))
- Show an error instead of playing an empty announcement when its file can't be loaded (#9031) ([2d5866b](https://github.com/jrhubott/music-assistant-server/commit/2d5866b36f5b1ac629504d094c3da169fa4a2bac))
- Don't log binary AirPlay metadata as text (#9021) ([742a5f8](https://github.com/jrhubott/music-assistant-server/commit/742a5f89a26084d0ba56c2b446d380a34b6093dc))
- ⬆️ Update music-assistant-frontend to 2.17.403 (#9034) ([bf8b0ad](https://github.com/jrhubott/music-assistant-server/commit/bf8b0ad8be1c2b6c2b06a465343073b610f4ac2e))

### Frontend: no new commits

## 2.11.0.dev202612161222

Built 2026-12-16 12:42 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/270f1224a4b6f27a7cc451f21122f8796f06dcd4) (270f1224a)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 24 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/e741863ad780...270f1224a4b6))

- Keep your settings when Music Assistant is open in more than one tab (#9033) ([d5fbafb](https://github.com/jrhubott/music-assistant-server/commit/d5fbafb487cef5cb6b3f30b4a71ea673094f328b))
- ⬆️ Update music-assistant-models to 1.1.264 (#9032) ([4d070e3](https://github.com/jrhubott/music-assistant-server/commit/4d070e3c7966164e50e9c9a63b0e0aaf276d34d1))
- Fix finding Qobuz albums by their barcode (#9028) ([3fc21fa](https://github.com/jrhubott/music-assistant-server/commit/3fc21fab2952bdd88d57af0446f8410d59044fa4))
- Require Home Assistant 2026.12 for the MCP server link (#7486) ([3dd1f82](https://github.com/jrhubott/music-assistant-server/commit/3dd1f8249f6de678f63accd02f6535e3e8890167))
- Fix Local files audiobook chapters playing Part 10 before Part 2 (#9024) ([147f9ee](https://github.com/jrhubott/music-assistant-server/commit/147f9eee3421ba825f61d6e0c0c628767937c1e9))
- Use the shared server context helper in Music Quiz and the demo player template (#8958) ([bc118c2](https://github.com/jrhubott/music-assistant-server/commit/bc118c2fab65c277596661383a73dc4ce8854ec1))
- Resume AirPlay speakers in a paused Sendspin group without reconnecting (#9018) ([b4a3749](https://github.com/jrhubott/music-assistant-server/commit/b4a3749fbc381235f738761a912e9f163f055d25))
- Stop hiding lights, screens and controllers by default (#9023) ([bc16896](https://github.com/jrhubott/music-assistant-server/commit/bc16896aac504e97ddc652bce5f8205cbc0c2379))
- Refuse to play media on a light, screen or controller (#9022) ([13d4bf2](https://github.com/jrhubott/music-assistant-server/commit/13d4bf27d55b5d6c15f0e1359788597cf9d49dc3))
- Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158) (#6434) ([a508b76](https://github.com/jrhubott/music-assistant-server/commit/a508b76bc332b87d836346010b356750f937c162))
- Bandcamp: update bandcamp API library dependency to 0.4.0 (#9019) ([a33d625](https://github.com/jrhubott/music-assistant-server/commit/a33d6259cc18fc455376c38f293cb0a93e98b246))
- Remove schedule item from Sounds menu (#9009) ([efc2d71](https://github.com/jrhubott/music-assistant-server/commit/efc2d713ac51c0a1ac6873cf24a877a8483b37a9))
- Remove the empty Plex Connect divider label from the translation source (#9015) ([0b7aa81](https://github.com/jrhubott/music-assistant-server/commit/0b7aa812a630232d4d7c95f9bf390fc47e22b62d))
- ⬆️ Update music-assistant-frontend to 2.17.402 (#9017) ([d48193f](https://github.com/jrhubott/music-assistant-server/commit/d48193f86f06a5cf143e74bc93b330c844272321))
- Play Apple Music library songs whose catalog version was replaced (#8904) ([849f9b7](https://github.com/jrhubott/music-assistant-server/commit/849f9b7ef2f9517bce0ae3afd440eea2b0ebc518))
- Show the formats a DLNA speaker supports in the logs and diagnostics (#9005) ([fd8c7b1](https://github.com/jrhubott/music-assistant-server/commit/fd8c7b1026c2d354576d63d06b758ea11524d557))
- Fix AI DJ breaks airing too often after the queue changes (#9014) ([ea83e05](https://github.com/jrhubott/music-assistant-server/commit/ea83e050e37c3a2ec9df0d77818bec8ba68d6524))
- Add a noteworthy-change label for the release blog post (#9013) ([5fd059f](https://github.com/jrhubott/music-assistant-server/commit/5fd059f75bb3327d34cc4e8032da781a8a1ac544))
- Lokalise translations update (#9011) ([e17e89c](https://github.com/jrhubott/music-assistant-server/commit/e17e89c3604cbd5c0fe24fb6107b91ff13f5101a))
- Fix live rewind for stations with different service IDs (#9003) ([13bc466](https://github.com/jrhubott/music-assistant-server/commit/13bc466a77eb30099a303cdd9d728819fed80141))
- Bump ya-passport-auth to 2.2.1 and drop [ma] extra across Yandex providers (#9012) ([08fbe39](https://github.com/jrhubott/music-assistant-server/commit/08fbe395f4f2ed208b6021e9acb1d0e7be636894))
- Bump actions/checkout from 7.0.0 to 7.0.1 (#9001) ([db1ca72](https://github.com/jrhubott/music-assistant-server/commit/db1ca721a27e9afd9c4e7408a5d9b84b07c6e036))
- ⬆️ Update music-assistant-frontend to 2.17.401 (#9010) ([a029e61](https://github.com/jrhubott/music-assistant-server/commit/a029e617c4970786f01d70e18039436200fb442c))
- Keep a playlist in the Endless Mix header while its songs are still coming (#9006) ([d3535a1](https://github.com/jrhubott/music-assistant-server/commit/d3535a19fe85583b0d9c0c8461242a18f83fe11e))

### Frontend: no new commits

## 2.11.0.dev202612150503

Built 2026-12-15 05:20 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e741863ad780fe3a3d1d06a5bb5420b6e9ecc720) (e741863ad)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 32 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/3da9a85345d2...e741863ad780))

- Start a radio station on Sonos without opening it twice (#9007) ([1b34d64](https://github.com/jrhubott/music-assistant-server/commit/1b34d64c0a9e67b7e91e02e6cfc1933c12cf823e))
- Fix multi-file audiobooks in Local files showing up more than once (#9008) ([bb2de5e](https://github.com/jrhubott/music-assistant-server/commit/bb2de5ee3f626b46b88ac0b89f8da898c3b21791))
- Count the last track of a queue as played in flow mode (#8999) ([d0d7224](https://github.com/jrhubott/music-assistant-server/commit/d0d722485503698be928f28f285dade67237fa31))
- Test that a Sendspin device's buttons are not handled as the user who connected it (#9002) ([34269f1](https://github.com/jrhubott/music-assistant-server/commit/34269f133abd7e05c043c3a49d8acbe56f832848))
- Play every track of an album that is not in your library (#8993) ([5f3f90d](https://github.com/jrhubott/music-assistant-server/commit/5f3f90da2380556d084df0f90c56b8a400fb84ed))
- Reduce CPU use during Sendspin group playback (#9000) ([7ed1d79](https://github.com/jrhubott/music-assistant-server/commit/7ed1d79f61572ca51c2b00a07352dd329e69d368))
- Fix rejected Airplay mDNS updates on Class B networks (#8996) ([829eb2d](https://github.com/jrhubott/music-assistant-server/commit/829eb2d798d3ed8b70175acd7a820a795fe777e4))
- Fix playing on an Apple TV right after Music Assistant starts (#8998) ([f16b58c](https://github.com/jrhubott/music-assistant-server/commit/f16b58c280b2e79bb94d2dfdaccda6526faffcc6))
- Show the track version in the title sent to speakers (#8997) ([9fec483](https://github.com/jrhubott/music-assistant-server/commit/9fec48386f9c3cca00b3e455e391e57707d34b1a))
- Bump async-upnp-client from 0.49.0 to 0.49.1 (#8970) ([9aba511](https://github.com/jrhubott/music-assistant-server/commit/9aba5110865701a694c2bc50a62963dbc07703c5))
- Update Yandex Music Connect (Ynison) provider to v4.6.7: fix repeated wave tracks and reuse Rotor batches (#8907) ([1a781ae](https://github.com/jrhubott/music-assistant-server/commit/1a781ae71a1d34ebf1d8b26348e8c13ea48c30d9))
- Don't add this server's own AirPlay Receiver as a player while the host's addresses change (#8961) ([2f23e67](https://github.com/jrhubott/music-assistant-server/commit/2f23e678dc1443fbf12fa45cdf4a41f6f89b9d58))
- Pin the remote access library to a fixed commit (#8995) ([a2849ee](https://github.com/jrhubott/music-assistant-server/commit/a2849ee8a657216f5659deb0f27f3d2e2d197523))
- Bump alexapy from 1.40.0 to 1.40.1 (#8969) ([af57d8b](https://github.com/jrhubott/music-assistant-server/commit/af57d8b26981d3a8d2752a0e5018a8493ceb0b6b))
- Bump mashumaro from 3.22 to 3.23 (#8968) ([a4fdc63](https://github.com/jrhubott/music-assistant-server/commit/a4fdc639525e6a0054a0ea963632d71277932d18))
- Bump yoto-api from 4.6.0 to 4.6.1 (#8967) ([dde3841](https://github.com/jrhubott/music-assistant-server/commit/dde38419d569d760d6fff8119409089ce56418ea))
- Update Yandex Music provider to v3.9.1: My Waves and Music Catalog browse hubs (#8911) ([052d826](https://github.com/jrhubott/music-assistant-server/commit/052d826ced50f37edf00821d273320c5aaf0a24f))
- Bump aiohttp from 3.14.4 to 3.14.5 (#8912) ([f01b8c4](https://github.com/jrhubott/music-assistant-server/commit/f01b8c49f64a292ef9ce8e80e8892ed97f46672a))
- Restore QQ Music provider to the server (#8921) ([226a6f8](https://github.com/jrhubott/music-assistant-server/commit/226a6f86ffcb110c2c8cc36eb4e1c12153369215))
- ⬆️ Update music-assistant-frontend to 2.17.400 (#8992) ([24b59ae](https://github.com/jrhubott/music-assistant-server/commit/24b59aec8fc54b4adf1d74d272af782c103e76e4))
- Show the release notes of a community provider update (#8990) ([8353274](https://github.com/jrhubott/music-assistant-server/commit/8353274c2c4726cc1b6389ff9def098cff4b791a))
- Sleep timer stops at the end of the track without playing the next one (#8989) ([e6cbad2](https://github.com/jrhubott/music-assistant-server/commit/e6cbad2ce5415b074a184703937cd7eb6c6ce887))
- Fix Sonos restarting a repeating track after a seek or resume with crossfade on (#8988) ([fe3dab3](https://github.com/jrhubott/music-assistant-server/commit/fe3dab3abf2da09c43159f35c101ddeadc156868))
- Keep AirPlay groups in sync after resume when a speaker has a sync adjust (#8983) ([411d5a9](https://github.com/jrhubott/music-assistant-server/commit/411d5a9f516f82b53bef7b6d2131101b6e970dd7))
- Say when the Home Assistant plugin is not connected at a Home Assistant sign-in (#8987) ([02766ef](https://github.com/jrhubott/music-assistant-server/commit/02766ef5f8c70ebdf40855a908fc0fbc2dafa9a1))
- Show discography releases that are on your music services as available (#8975) ([bbceaeb](https://github.com/jrhubott/music-assistant-server/commit/bbceaeb06c0812c5389f70a74d897e02751d2041))
- Ask the provider only once when refreshing an item (#8984) ([ac2040a](https://github.com/jrhubott/music-assistant-server/commit/ac2040a90dded3c5418d77b4c0aa841c52da8925))
- Lokalise translations update (#8985) ([3f9d336](https://github.com/jrhubott/music-assistant-server/commit/3f9d336fc2d3cae91913f2582c6d7c96f7e65612))
- Show new podcast episodes right after a refresh or library sync (#8979) ([c92caad](https://github.com/jrhubott/music-assistant-server/commit/c92caad54f0f02ca0803c55703c5429513f25d83))
- Clearer and corrected setting help texts (#8980) ([658bb99](https://github.com/jrhubott/music-assistant-server/commit/658bb9993545e0e82b888abbcef2d0743db451b4))
- Show discography releases you opened before as available (#8966) ([bd853e3](https://github.com/jrhubott/music-assistant-server/commit/bd853e37e1eb0133e8ad3718788ef2927860ae34))
- Keep an issue that lists the unmaintained providers and when they move (#8978) ([5ff72c8](https://github.com/jrhubott/music-assistant-server/commit/5ff72c8aa27a6984a521a4472cc7aaa6af60bc71))

### Frontend: no new commits

## 2.11.0.dev202612132159

Built 2026-12-13 22:16 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/3da9a85345d20abbed2dffc0ea7b388f03a5c2c0) (3da9a8534)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/8db01f1bbe74...3da9a85345d2))

- Add a radio segue style to the standard crossfade ([6a796b9](https://github.com/jrhubott/music-assistant-server/commit/6a796b936634d0a4d2c000d6f6070a814ebace77))

### Frontend: no new commits

## 2.11.0.dev202612132041

Built 2026-12-13 21:05 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/8db01f1bbe74b94f9e314e5378660013a608ff55) (8db01f1bb)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/fbd1bb73ec041727da10f0abc7d55e3fec663c95) (fbd1bb73e)

### Server: 26 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/05e1bc189ee6...8db01f1bbe74))

- Mark Audible as unmaintained (#8976) ([1464a61](https://github.com/jrhubott/music-assistant-server/commit/1464a615e8dd6564d228e133e24b0018c3738cbf))
- Fix WiiM volume going up a step when AirPlay starts (#8977) ([0b59b79](https://github.com/jrhubott/music-assistant-server/commit/0b59b7905dcdb7dfffc52dc19459a0323aadd96b))
- Refresh item downloads the feed of an RSS podcast again (#8962) ([87d7fee](https://github.com/jrhubott/music-assistant-server/commit/87d7feecd2a4862f742181a3899c3b290deaf961))
- Fix the documentation link of five providers (#8974) ([9ff5c07](https://github.com/jrhubott/music-assistant-server/commit/9ff5c073093a94f4a4e191c4d15dc87bf3af85c8))
- Grey out track by track again on Samsung WAM speakers (#8971) ([f8b1d67](https://github.com/jrhubott/music-assistant-server/commit/f8b1d6774b4b850bffea51eea32861eea01827dc))
- Use one shared check for which output handles a player's volume (#8963) ([4a836bf](https://github.com/jrhubott/music-assistant-server/commit/4a836bfaa9390708923f0bde82e95555d683665b))
- Leave bootlegs and other unfindable releases out of the artist discography (#8965) ([ff38fd3](https://github.com/jrhubott/music-assistant-server/commit/ff38fd3b559264da0f6811e8256bd5eb333e5ba3))
- Add a second maintainer for Jellyfin (#8964) ([eab9493](https://github.com/jrhubott/music-assistant-server/commit/eab9493bb4d90381094debeb1214c7e582ee187b))
- Fix WiiM volume jumping back when it plays over Squeezelite (#8959) ([b6cb7be](https://github.com/jrhubott/music-assistant-server/commit/b6cb7be2b9406fd23b8e375eba2a791e1fa6ccb5))
- Transferring an empty queue no longer clears the other player's queue (#8948) ([cab79ab](https://github.com/jrhubott/music-assistant-server/commit/cab79ab52d9e52567a74b6238ffb6c28b7fd434b))
- Show a speaker in a Google Cast group as playing while the group plays (#8953) ([1209b28](https://github.com/jrhubott/music-assistant-server/commit/1209b282a2ede92da32bf0118f75786662cb28e7))
- Shorter garbage collection pauses on slow hosts (#8957) ([f5da5a3](https://github.com/jrhubott/music-assistant-server/commit/f5da5a3a8ec1ebfbc2a83266197073fbf6e773d3))
- Update airplay-cli to v0.5.29 (#8960) ([4b32e80](https://github.com/jrhubott/music-assistant-server/commit/4b32e806259059c67d9cc64d575b9c91e67698e4))
- Update airplay-cli to v0.5.28 (#8950) ([a3a9b27](https://github.com/jrhubott/music-assistant-server/commit/a3a9b27db7a63be01e34053bc35a95f356d46628))
- Keep cached artwork for unchanged local files during a full re-read (#8956) ([3107508](https://github.com/jrhubott/music-assistant-server/commit/3107508b159e715e7e62736017ca0fba2a63af8b))
- Don't run commands from Snapcast, Sonos, Samsung WAM and MPD players as the user who connected them (#8952) ([668f9d5](https://github.com/jrhubott/music-assistant-server/commit/668f9d5fe982e13a64065ddd67bdd115bba90b81))
- ⬆️ Update music-assistant-frontend to 2.17.399 (#8955) ([e77500d](https://github.com/jrhubott/music-assistant-server/commit/e77500d8c89ca0344c22601c58c1cdc36fecd34f))
- Clearer help texts for the power control and play media override settings (#8954) ([ba3345b](https://github.com/jrhubott/music-assistant-server/commit/ba3345b4a5d6c80f768b83f8082981cf98081083))
- Don't run background work as the user who triggered it (#8951) ([67d4463](https://github.com/jrhubott/music-assistant-server/commit/67d44639d80d9c06bce96ab3149c5579ebaffe44))
- Fill in the release year for tracks already in your playlists (#8947) ([3b66d0e](https://github.com/jrhubott/music-assistant-server/commit/3b66d0e2a12cd656da687030d26ca459d6af7478))
- Let AirPlay speakers join a playing group sooner (#8949) ([aebcd52](https://github.com/jrhubott/music-assistant-server/commit/aebcd52a6b210514a41873cbc1df0b4674cbe416))
- Fix WiiM showing as paused after stopping Chromecast playback (#8944) ([66e9c0a](https://github.com/jrhubott/music-assistant-server/commit/66e9c0ab5a3ff6fe838c63ac5c733437c0b0fcb3))
- Open the Music Assistant app from an iPhone's AirPlay widget (#8943) ([4fcbccf](https://github.com/jrhubott/music-assistant-server/commit/4fcbccf911a183e8cab15e53b170e732f70274fe))
- Don't run AirPlay remote control commands as the user who started playback (#8941) ([b867ada](https://github.com/jrhubott/music-assistant-server/commit/b867ada896e8ee1f99529a31a8d459506d84db2b))
- Guard the Home Assistant username auto-link (#7871) ([9c5f4e5](https://github.com/jrhubott/music-assistant-server/commit/9c5f4e58cba2699fc3c732991ada262b94438e29))
- Clearer description for the artist play order setting (#8940) ([6f99657](https://github.com/jrhubott/music-assistant-server/commit/6f9965715dd0ce923e630d571ebd72057d47f639))

### Frontend: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/3e779275073e...fbd1bb73ec04))

- Skip the song a thumbs down dislikes ([62deaf8](https://github.com/jrhubott/music-assistant-frontend/commit/62deaf8f105fc96af5635645f80fbb4dd897d044))
- Hidden players are no longer offered in the group controls (#3627) ([13e59d7](https://github.com/jrhubott/music-assistant-frontend/commit/13e59d76c4b7bcc1073f9e7fd281cef29863736d))

## 2.11.0.dev202612131905

Built 2026-12-13 19:25 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/05e1bc189ee6a6f9b2836eea60066311481063ca) (05e1bc189)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/3e779275073ee82416483db1f88bed7f7b9bbabf) (3e7792750)

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/5d92bea79802...05e1bc189ee6))

- Add a setting to keep new players out of Home Assistant ([6dd344b](https://github.com/jrhubott/music-assistant-server/commit/6dd344b728cff4b04970de7b1156389c4a2966c0))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/2ff53ceaefac...3e779275073e))

- Make the thumbs the default rating controls ([f190045](https://github.com/jrhubott/music-assistant-frontend/commit/f1900455b98b895ee2383e241994838bd680c961))

## 2.11.0.dev202612131815

Built 2026-12-13 18:30 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/5d92bea798022316e447757bedb01e183b81b521) (5d92bea79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2ff53ceaefac3ed1483e52317c35f8719cca39c3) (2ff53ceae)

### Server: no new commits

### Frontend: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/2b7005935902...2ff53ceaefac))

- Show the signed-in user's favorite state of the playing item ([5b18fa3](https://github.com/jrhubott/music-assistant-frontend/commit/5b18fa35e3fb38284b25ce025ac5e8556a5d82b4))
- Add an optional thumbs up and down to the players ([88344c4](https://github.com/jrhubott/music-assistant-frontend/commit/88344c46f4b0c7ea381d55247475dcb7869b87a8))

## 2.11.0.dev202612131736

Built 2026-12-13 18:02 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/5d92bea798022316e447757bedb01e183b81b521) (5d92bea79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2b7005935902b3a3e4a062cdef4b9f014558df8c) (2b7005935)

### Server: no new commits

### Frontend: 10 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/68a1be4510bf...2b7005935902))

- Keep queue toasts usable over the search dialog ([2efb3ac](https://github.com/jrhubott/music-assistant-frontend/commit/2efb3ac9bb315c1720b1e9b74b3357570f083757))
- Test the queue actions and keep existing tests focused ([aa613be](https://github.com/jrhubott/music-assistant-frontend/commit/aa613be61ae95cc8baa4dd315f49a465f3a07714))
- Add queue button settings and queue a selection ([36117a2](https://github.com/jrhubott/music-assistant-frontend/commit/36117a2ceec7657b3fb52b1daa64d1d9944a5fa6))
- Let the detail page play button play next or add to queue ([d6aa60d](https://github.com/jrhubott/music-assistant-frontend/commit/d6aa60d87b75bb7e028bcc3519143b0e5ef3c464))
- Show play next and add to queue on track rows ([ba7c737](https://github.com/jrhubott/music-assistant-frontend/commit/ba7c737a23f0c96deb9abc72a838b8c22561c2c1))
- Queue search results with play next and add to queue ([a766607](https://github.com/jrhubott/music-assistant-frontend/commit/a76660737f3418dc97c1988bd671dbec58640c91))
- Add play next and add to queue actions with undo ([6264aa2](https://github.com/jrhubott/music-assistant-frontend/commit/6264aa2fcf01e8cdd7cb273374f54b0df270110c))
- Show settings that can't be changed as fixed values (#3624) ([9175de4](https://github.com/jrhubott/music-assistant-frontend/commit/9175de427789e32a27e67fa30b5bc5e0a70daf28))
- Ask before a browser becomes a player (#3625) ([be20092](https://github.com/jrhubott/music-assistant-frontend/commit/be200927db39564da5472d19cb528d454aa8f755))
- Show the release year column on narrower screens (#3623) ([5ee0a3c](https://github.com/jrhubott/music-assistant-frontend/commit/5ee0a3c0f7037e0bba6e54ff2aec6a37643e63b8))

## 2.11.0.dev202612130103

Built 2026-12-13 01:29 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/5d92bea798022316e447757bedb01e183b81b521) (5d92bea79)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/68a1be4510bf514db97cfdf382bcac5b857fc1f6) (68a1be451)

### Server: 25 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/3113bab4ac56...5d92bea79802))

- Give a playlist add the retries of a user action ([deb7fee](https://github.com/jrhubott/music-assistant-server/commit/deb7feed386d0f67468e6b1fbc6e9d3ed2b66676))
- Update airplay-cli to v0.5.27 (#8945) ([013c53c](https://github.com/jrhubott/music-assistant-server/commit/013c53c2fa91b69b1e1b7269bf91e9fcffa40288))
- Update airplay-cli to v0.5.26 (#8942) ([c9168a7](https://github.com/jrhubott/music-assistant-server/commit/c9168a7defb8feeaa5f12aa10b0fe9c1723be368))
- Don't drop AirPlay speakers that are still on the network (#8936) ([ee211a5](https://github.com/jrhubott/music-assistant-server/commit/ee211a51f5982ae9bcab0efb6a8eec3761644487))
- Start an Endless Mix right away while a music service is rate limited (#8938) ([8bbafb2](https://github.com/jrhubott/music-assistant-server/commit/8bbafb211fdec0b40c0300f8560cffde4620a7ef))
- Keep library views fast after a big sync or an unclean shutdown (#8939) ([7efeb0d](https://github.com/jrhubott/music-assistant-server/commit/7efeb0dc57f2ae91163aceb4d36299854709f4c0))
- Keep an album's details when one of its tracks is refreshed (#8893) ([af51bfd](https://github.com/jrhubott/music-assistant-server/commit/af51bfde3dafb954782a9cf5571e01e7b1413874))
- Match a combined artist credit to a track's separate artists (#8909) ([1a5e764](https://github.com/jrhubott/music-assistant-server/commit/1a5e764e8b3bee02dd41bb04d74cd5246591f570))
- Prefer a library copy when resuming an audiobook (#8927) ([7fe804c](https://github.com/jrhubott/music-assistant-server/commit/7fe804c126db1177d7faad9d3c4fd0aefde27f3b))
- Avoid unnecessary Audible license requests when saving progress (#8923) ([0897ba5](https://github.com/jrhubott/music-assistant-server/commit/0897ba5ec83c34b873a829eeec22ef2e9101fc0e))
- Add missing player information to ListenBrainz scrobble reports (#8899) ([920422c](https://github.com/jrhubott/music-assistant-server/commit/920422c34b5d98851d59c06010c26214e55cc9cf))
- Fix slow artists list with the Album Artist filter (#8937) ([abd5577](https://github.com/jrhubott/music-assistant-server/commit/abd5577c7acb707074d683166aa6006e415f5db0))
- Show album and track versions even when one music service fails (#8935) ([8e09c4d](https://github.com/jrhubott/music-assistant-server/commit/8e09c4d2c8092fc9c03ac5cabf95f73fe95e4ff7))
- Alexa: let alexapy restore the saved Amazon session (#8890) ([3413552](https://github.com/jrhubott/music-assistant-server/commit/3413552df61f0e92e5dc7d5b4adea284cc3ef3d6))
- Fix short gaps in Sendspin groups at the start of Spotify playback (#8930) ([44daa56](https://github.com/jrhubott/music-assistant-server/commit/44daa560ccbdaa418ddcf0b55d8ffcfa27b9b8dc))
- Recognise more doorbell and notification clips as sound effects (#8933) ([9081a26](https://github.com/jrhubott/music-assistant-server/commit/9081a263253e61809628c7ea3ebb34dc46f09215))
- Keep audio flowing at crossfades into Spotify tracks (#8931) ([f810a77](https://github.com/jrhubott/music-assistant-server/commit/f810a774a540f3cc0b65a899951f7689ff080b81))
- Share new Music Assistant playlists with all users by default (#8928) ([02ed343](https://github.com/jrhubott/music-assistant-server/commit/02ed343d925917b3cee00dacd5d4a62d6ef50e99))
- Turn Autoplay on by default (#8917) ([0e50194](https://github.com/jrhubott/music-assistant-server/commit/0e50194e088e0a7d75fd9ec5d95bfbd9d2b05ee7))
- Play the tracks you add before the Autoplay tracks (#8929) ([1d66aa8](https://github.com/jrhubott/music-assistant-server/commit/1d66aa8df4593825c091e3f473ed803324629dc8))
- Show fewer recommendation rows on the home screen by default (#8918) ([396fd9d](https://github.com/jrhubott/music-assistant-server/commit/396fd9da263aed630e24a9ea2ffff54ca95d8881))
- Update NetEase Cloud Music provider maintainers (#8920) ([9fdeda5](https://github.com/jrhubott/music-assistant-server/commit/9fdeda50796f69332b328541d9310af8adef8487))
- ⬆️ Update music-assistant-frontend to 2.17.398 (#8919) ([1046cbe](https://github.com/jrhubott/music-assistant-server/commit/1046cbe565e56439139e1476b22eb7ac343e491b))
- Update the Hue Entertainment library to 0.6.2 (#8916) ([e53b636](https://github.com/jrhubott/music-assistant-server/commit/e53b63699d09689df30432a4163f7616dea63bea))
- Update airplay-cli to v0.5.25 (#8914) ([4697676](https://github.com/jrhubott/music-assistant-server/commit/4697676e51b34e69ad6fb2f7ffa2fb74a67c6457))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/d696f5fb09f4...68a1be4510bf))

- Show Autoplay tracks in their own section below the queue (#3621) ([5f8db88](https://github.com/jrhubott/music-assistant-frontend/commit/5f8db88827a89068827b6fb5b522081551779a4b))

## 2.11.0.dev202612121103

Built 2026-12-12 11:19 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/3113bab4ac56ef5745a15648653b3eb251e99dd5) (3113bab4a)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/d696f5fb09f428ecbfdbc9f31317f49d6b21da07) (d696f5fb0)

### Server: 16 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/b2ab0b35fa02...3113bab4ac56))

- Faster seek and skip on AirPlay speakers in a Sendspin group (#8906) ([2a6fa05](https://github.com/jrhubott/music-assistant-server/commit/2a6fa05635a08631c63f45f54cbe24bc34dfe972))
- Bring an AirPlay stereo pair back into its group after a short dropout (#8898) ([313af5e](https://github.com/jrhubott/music-assistant-server/commit/313af5e9c8ed91e7056567ba77f7b023194c0dd2))
- Hide the Spotify recently played rows on the home screen by default (#8915) ([7337b97](https://github.com/jrhubott/music-assistant-server/commit/7337b97fca3c75961932d6e6bd442ecef584c647))
- Link album tracks added after the album was matched on MusicBrainz (#8768) ([4d1b583](https://github.com/jrhubott/music-assistant-server/commit/4d1b583b74723a5515d0652b6217003ef14ae02f))
- Update Yandex Music provider to v3.8.31: UGC similar artists and ID3v2 seek fixes (#8897) ([753220a](https://github.com/jrhubott/music-assistant-server/commit/753220ae0822ff37f5ad0d89a26d27da66231aac))
- Keep live radio now-playing info up to date on Sonos S1 (#8878) ([2143377](https://github.com/jrhubott/music-assistant-server/commit/2143377867e5e04e8d051656f8187ed6f8bfd6e9))
- ⬆️ Update music-assistant-frontend to 2.17.397 (#8895) ([18f9972](https://github.com/jrhubott/music-assistant-server/commit/18f9972201d2cec0d11563f68dcae8a46be9148a))
- Keep an AirPlay group playing when a stereo pair in it loses a speaker (#8816) ([a4a1f63](https://github.com/jrhubott/music-assistant-server/commit/a4a1f63c05ab4b68a8e8add44a32302744d23ff4))
- Alexa: ask the skill to start in French instead of only naming it (#8881) ([feb775d](https://github.com/jrhubott/music-assistant-server/commit/feb775d28a96769c7dfa30a94daadb571ba0e2ce))
- Show Sonos home theater options only on soundbars and the Amp (#8892) ([78aca4a](https://github.com/jrhubott/music-assistant-server/commit/78aca4a5fe81d4bbe8ce23a41b369b1797c7f052))
- ⬆️ Update music-assistant-frontend to 2.17.396 (#8891) ([bc07af0](https://github.com/jrhubott/music-assistant-server/commit/bc07af0a5a467310cdc0f9df62dbe89b26f50a77))
- Release candidates from their own rc branch, so stable stays the stable line (#8886) ([805ba08](https://github.com/jrhubott/music-assistant-server/commit/805ba084dc096a03849167951cdadc3f80709efa))
- Make 3 seconds the shortest crossfade duration (#8888) ([98eab44](https://github.com/jrhubott/music-assistant-server/commit/98eab44b813ec91a19844902b0bdff036f611422))
- Keep audio inputs out of Home Assistant and the player list (#8889) ([f5083cd](https://github.com/jrhubott/music-assistant-server/commit/f5083cd6031099e2c4fc26598b02befd8222fbb3))
- Reach MusicBrainz the same way from every part of the server (#8871) ([0db9b6e](https://github.com/jrhubott/music-assistant-server/commit/0db9b6eeba3f645147dca582c9ee3ce222899193))
- Playing a track keeps the queue only while it is in use (#8884) ([2b14783](https://github.com/jrhubott/music-assistant-server/commit/2b14783dbdb6c3d737efbb09aa61380a70fa11cb))

### Frontend: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/9d3f51715e5e...d696f5fb09f4))

- Show the sources of playlist tracks as an optional column (#3619) ([93c0534](https://github.com/jrhubott/music-assistant-frontend/commit/93c053477905f9882fd3b5bd38cca3af45f8be5c))
- Keep menus above the player bar (#3618) ([56458d7](https://github.com/jrhubott/music-assistant-frontend/commit/56458d72931244b1a1ae0e74fb7604d448bad162))
- Let members add to playlists they can edit (#3615) ([e3ba55e](https://github.com/jrhubott/music-assistant-frontend/commit/e3ba55e0d5872738e0132ffb47a13ee32e23830a))
- Let the server decide how Play now plays from an item's menu (#3617) ([f06469c](https://github.com/jrhubott/music-assistant-frontend/commit/f06469cbf9408b0e982a511e7d1f8ca50bef43b1))
- Keep Play now in a track's menu with the automatic play default (#3616) ([cd3d0a3](https://github.com/jrhubott/music-assistant-frontend/commit/cd3d0a3c0443e482312c045270aaf03fcad9706f))

## 2.11.0.dev202612110324

Built 2026-12-11 03:50 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/b2ab0b35fa0282e133ed719fce6b70fd679c4690) (b2ab0b35f)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/9d3f51715e5ee59f7843da78fef1ab55c3a7e5ec) (9d3f51715)

### Server: 41 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/0ee4e1d68f9b...b2ab0b35fa02))

- Let a manual release choose its base image (#8885) ([8109772](https://github.com/jrhubott/music-assistant-server/commit/8109772755029407def825bac16b6cdacfd702e6))
- Use the patched meteorjson fork in place of orjson (#8883) ([c503bd8](https://github.com/jrhubott/music-assistant-server/commit/c503bd89759039d5dceccd4ee3a73b93964fc607))
- Ask password-protected Macs for their AirPlay password instead of a pairing code (#8879) ([59b5002](https://github.com/jrhubott/music-assistant-server/commit/59b50027d23e56e5d91c55f3152ed721cac027ef))
- Fix pause being ignored on WiiM while a track loads (#8880) ([3bec1f8](https://github.com/jrhubott/music-assistant-server/commit/3bec1f806bc84d88e85c00b2d85f19442b290489))
- Yandex Music Connect (Ynison): add volume sync and harden WebSocket client (#8855) ([4651281](https://github.com/jrhubott/music-assistant-server/commit/4651281c23ba7632a4b927e717433cb00d705cce))
- Keep track names whole when a dash sits inside brackets (#8877) ([d6e130f](https://github.com/jrhubott/music-assistant-server/commit/d6e130ff83e48eced5a8b3dc5e233be371d208b0))
- Keep an enabled admin when admins disable or delete each other (#8864) ([2f2dae9](https://github.com/jrhubott/music-assistant-server/commit/2f2dae921dc8c81a8849813a40b0bb5473629604))
- Refresh the Plex Discover rows after a library change is synced (#8848) ([f622a1b](https://github.com/jrhubott/music-assistant-server/commit/f622a1b607aea665df55958dfc9b42a323965e00))
- Drop playlist artwork the built-in provider refuses to serve (#8775) ([9099978](https://github.com/jrhubott/music-assistant-server/commit/90999785ea7f58336dfb9ae1c0cda6bc41fd9f31))
- Use fewer MusicBrainz requests when an album is opened by its MusicBrainz id (#8705) ([7e48357](https://github.com/jrhubott/music-assistant-server/commit/7e4835722ec3f1d499324dab15be1b4f1f0aa63e))
- Keep the next track playing when a speaker group gets a new leader (#8868) ([956661e](https://github.com/jrhubott/music-assistant-server/commit/956661eccbd1a4a5384128db48d86fdca77d4ecf))
- Log where an HLS segment gets stuck on its way to the speaker (#8869) ([c77171f](https://github.com/jrhubott/music-assistant-server/commit/c77171f015df29441551a8041d19b47ea26a3644))
- No false 'running out of audio' warning for a Sonos speaker that plays on (#8866) ([d3d40b6](https://github.com/jrhubott/music-assistant-server/commit/d3d40b63fe5a46ca54743e59f2de4075a70eb558))
- Point Sendspin pairing texts at setting the player up again (#8876) ([97f86f9](https://github.com/jrhubott/music-assistant-server/commit/97f86f9ef8487649d2b9a65e677e6f0203da3afb))
- Test that a Sendspin bridged speaker follows a new group leader (#8875) ([51d50b6](https://github.com/jrhubott/music-assistant-server/commit/51d50b6475c5558e67e90e8762c37ccffad8f52d))
- Keep live audio source sessions in a part of their own in the players controller (#8858) ([f45698c](https://github.com/jrhubott/music-assistant-server/commit/f45698c2646718193b3e31ed349769c23937454f))
- Use one name in the code for a player's own output (#8859) ([0a1ffea](https://github.com/jrhubott/music-assistant-server/commit/0a1ffea5bb861a22200e525f23108bd662f06531))
- Remove an unused playback hook from the player model (#8857) ([9dd0aaf](https://github.com/jrhubott/music-assistant-server/commit/9dd0aafa64ac6aeae4eed117bf660b193037b1bb))
- Fix builtin playlist tracks playing from the wrong Local files source while a share is down (#8845) ([5d5a878](https://github.com/jrhubott/music-assistant-server/commit/5d5a878186918b910bab754508cfb339370512e2))
- Share smart playlists with your household, like built-in playlists (#8774) ([8b7f3d5](https://github.com/jrhubott/music-assistant-server/commit/8b7f3d55297d3342f7acf335081c45e1e45e36a4))
- ⬆️ Update music-assistant-models to 1.1.262 (#8873) ([131a982](https://github.com/jrhubott/music-assistant-server/commit/131a9822e112280f2a7352752bd7124db51c19ab))
- ⬆️ Update music-assistant-frontend to 2.17.395 (#8872) ([4376131](https://github.com/jrhubott/music-assistant-server/commit/437613128adf8bc4d43176cd632d4573f161a3de))
- Work out the playing position of the player queue in one place (#8862) ([9b3791c](https://github.com/jrhubott/music-assistant-server/commit/9b3791c82ff2d7c737431dedcb56c4d4110cea23))
- Local files: look up albums in folders named like "Hits Vol. 2" on MusicBrainz (#8870) ([af253f2](https://github.com/jrhubott/music-assistant-server/commit/af253f24034f305289ba689da1d4d37a6326864e))
- Less stutter risk during Local files metadata updates of big artists (#8867) ([31c94b6](https://github.com/jrhubott/music-assistant-server/commit/31c94b66fa66b04560789dd9bb4e2d3a508464c1))
- Local files: complete an album with missing tags through MusicBrainz (#8812) ([577f5b7](https://github.com/jrhubott/music-assistant-server/commit/577f5b7bca65736c7642e7d918602478814491c9))
- Make the player queue tracker easier to read (#8861) ([d818453](https://github.com/jrhubott/music-assistant-server/commit/d818453f4f791fd7975b26b8c26f3a7cdf93ebde))
- Find songs on your other local sources when migrating a playlist (#8865) ([876fd03](https://github.com/jrhubott/music-assistant-server/commit/876fd0357a36abc8e907c8da87ef5d3192da7ee3))
- Move and restore a queue's content through one shared step (#8854) ([760f100](https://github.com/jrhubott/music-assistant-server/commit/760f100f122dcad093f565442a44f4a77fef1be1))
- Move MSX Bridge, FastMCP Server and Yandex Smart Home to the community catalog (#8852) ([9515f92](https://github.com/jrhubott/music-assistant-server/commit/9515f92722a45963dd8ab06c4f030e0a34dd5ca9))
- Let providers declare protocol and bridge capabilities (#8853) ([aede191](https://github.com/jrhubott/music-assistant-server/commit/aede1916f73379b15673393b7d2078c0c8af6417))
- Open an issue when a provider is ready to move to the community catalog (#8851) ([8455dcf](https://github.com/jrhubott/music-assistant-server/commit/8455dcfab6db84884e166e53e58c515a58667eed))
- Keep the "play next" picks when the Music Quiz gives a queue back (#8850) ([21ab8f8](https://github.com/jrhubott/music-assistant-server/commit/21ab8f8341dbf2b6e828b017f6ad5d2134033194))
- Make the player lock tests wait for the command instead of a fixed time (#8860) ([03eef3e](https://github.com/jrhubott/music-assistant-server/commit/03eef3e55c9935d7416512fd96ddcdd69e805122))
- Tell three doubled player scenarios once (#8856) ([9623d2c](https://github.com/jrhubott/music-assistant-server/commit/9623d2c1816641f1bc8b57c79dc53a90375a9a82))
- Keep the player queue's stream slot rules in one place (#8844) ([4922261](https://github.com/jrhubott/music-assistant-server/commit/4922261304537ea580430de1cca8b13a1cc2dbf6))
- Move the sleep timer of the player queue into a file of its own (#8843) ([989525b](https://github.com/jrhubott/music-assistant-server/commit/989525b7c6ad61194570bb2335675de4764fe337))
- Keep Cast speakers in sync on the new Sendspin Cast receiver (#8849) ([d1e1601](https://github.com/jrhubott/music-assistant-server/commit/d1e16014807db3c16f53bacfaf946edb850dbc9f))
- Log the full error when a clean-up step of a player fails (#8821) ([a6db1f2](https://github.com/jrhubott/music-assistant-server/commit/a6db1f2b2474c332762d219d534a7a11f60f9805))
- Bring the demo player provider template up to date (#8796) ([34b146d](https://github.com/jrhubott/music-assistant-server/commit/34b146dc80f78105e7efca9f832fbe6a2d6c6722))
- …and more, see the compare link

### Frontend: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/11d29926c42c...9d3f51715e5e))

- Show info in the menu of a radio station (#3614) ([3916c42](https://github.com/jrhubott/music-assistant-frontend/commit/3916c42fc12ed5e292c3bbae22f896a4db81346f))
- Keep a smart playlist's track limit when you edit its rules (#3612) ([af32b52](https://github.com/jrhubott/music-assistant-frontend/commit/af32b52cd9a380031aed057d1a1c352f9bf7bd37))
- Use Discover's scroll rows for the marketplace suggestions (#3606) ([64917ea](https://github.com/jrhubott/music-assistant-frontend/commit/64917ead82cad8e166e6e50e5250535b5cb74cd2))
- Keep a Discover row's filters on its View all page (#3608) ([2c04306](https://github.com/jrhubott/music-assistant-frontend/commit/2c0430693f5aac99d70f233153ec0b6b55bd7862))
- Share smart playlists with your household, like built-in playlists (#3607) ([77a64b8](https://github.com/jrhubott/music-assistant-frontend/commit/77a64b8176cc7e558a2f770fe1b32d8fcdb08d88))

## 2.11.0.dev202612092054

Built 2026-12-09 21:16 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/0ee4e1d68f9b0c218a5ec4863df25937b8ed0940) (0ee4e1d68)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/11d29926c42cb9883f5ccc94bf5af6a7fcf9235d) (11d29926c)

### Server: 64 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/56b00981030a...0ee4e1d68f9b))

- Update Sendspin over Cast to Sendspin 1.0.0-rc2 (#8846) ([e7a27b3](https://github.com/jrhubott/music-assistant-server/commit/e7a27b33374d57d63a47124bbd7227ea811b413b))
- Fix flaky Snapcast play-out test (#8847) ([ebfd22c](https://github.com/jrhubott/music-assistant-server/commit/ebfd22cfd6219eb9c9fa39438adac7e0fd1fc8aa))
- Correct a WiiM start that steps after it was measured, instead of restarting its stream (#8835) ([9b21c74](https://github.com/jrhubott/music-assistant-server/commit/9b21c749852c837d189bcb16c8e0003b358aee00))
- Keep Sendspin line-in pitch steady after network stalls (#8836) ([94fa863](https://github.com/jrhubott/music-assistant-server/commit/94fa8638639b6dfa2392ffcf04b21effb0f33859))
- Split two long player state methods into smaller parts (#8818) ([1e5aaca](https://github.com/jrhubott/music-assistant-server/commit/1e5aaca5c6caa0859c08c5d51088c9aba9aae623))
- Tidy up how announcements remember and restore what a player was doing (#8840) ([13890aa](https://github.com/jrhubott/music-assistant-server/commit/13890aacd8c566f98ce7af1c8d82fe8d39c29140))
- Write the shared rules of the player queue once (#8839) ([b85b6aa](https://github.com/jrhubott/music-assistant-server/commit/b85b6aafd99bba50bfc8597faea449bf05bae0be))
- Tidy up the player queues code (#8838) ([84f10c2](https://github.com/jrhubott/music-assistant-server/commit/84f10c2238654ea86e44b19cff4f2e8d1cf908f8))
- Tidy up the player grouping code (#8823) ([d9a39eb](https://github.com/jrhubott/music-assistant-server/commit/d9a39eb8789b2f6efb722f73c45454d98eb70824))
- Keep the Sendspin stream running on seeks and skips (#8842) ([1c88322](https://github.com/jrhubott/music-assistant-server/commit/1c88322d7d05bfb118c07cba4640853d1fdc9476))
- Remove unused code from the player models and controller (#8819) ([62971c2](https://github.com/jrhubott/music-assistant-server/commit/62971c27cb537fd448a02c0cad13584cbe0f538e))
- Show a newly formed speaker group right away instead of after two seconds (#8803) ([93b0855](https://github.com/jrhubott/music-assistant-server/commit/93b0855580cf1fd51ca03777d1a1ab508b034fd5))
- Tidy up small parts of the players controller (#8820) ([37d6469](https://github.com/jrhubott/music-assistant-server/commit/37d646901b8e28bfc1a828b629413c698087fbed))
- Clearer descriptions of the player queue commands in the API docs (#8837) ([27327d6](https://github.com/jrhubott/music-assistant-server/commit/27327d6b39ec538a7f11e5bce9f71952fd6dee74))
- Bring the player queues README in line with the code (#8793) ([06d8e3e](https://github.com/jrhubott/music-assistant-server/commit/06d8e3ed6ca4ed0e13648f3da2a7c66c101e7966))
- Show a clear message when a queue item can no longer be moved or removed (#8817) ([2f4121d](https://github.com/jrhubott/music-assistant-server/commit/2f4121d526bdaedf26e03cd034ef075e7553ab03))
- Apply a Discover row's filters when browsing it in full (#8780) ([2c99cf8](https://github.com/jrhubott/music-assistant-server/commit/2c99cf8659a831c74252805ec8fcc3b857023961))
- Identify more albums on MusicBrainz by their barcode (#8832) ([7af780e](https://github.com/jrhubott/music-assistant-server/commit/7af780ecedb7229cc0356a2549d74629a3787529))
- Skip tracks in a Spotify Connect session on WiiM speakers (#8831) ([d01c748](https://github.com/jrhubott/music-assistant-server/commit/d01c7483be2fff598b027596338139d758a0e595))
- Remember "play next" picks and the Smart Fades order after a restart (#8813) ([50ed13a](https://github.com/jrhubott/music-assistant-server/commit/50ed13a07c87f3df67740533df1111e5132f48a8))
- Make the code that starts a queue easier to follow (#8822) ([775fd5a](https://github.com/jrhubott/music-assistant-server/commit/775fd5a2ebe633ed8456169b1b36758984b06389))
- Resume a switched-off player only once when auto play is on (#8799) ([cf14098](https://github.com/jrhubott/music-assistant-server/commit/cf14098b4b3da9f7a204233b3c26362623eb677e))
- Check the chime address and the player access of two player commands (#8790) ([8cd2f0a](https://github.com/jrhubott/music-assistant-server/commit/8cd2f0aad665e71712d9d8fe0097c36889b31373))
- Fix the position of a repeating track on players that play one continuous stream (#8806) ([13bc093](https://github.com/jrhubott/music-assistant-server/commit/13bc0932016c27be0d8bc637fbbb02aa2a5a0a12))
- Keep a WiiM that plays over Squeezelite in its sync group (#8772) ([53d6adc](https://github.com/jrhubott/music-assistant-server/commit/53d6adc2fb7d0f10e36e59cedb1935b721686aa0))
- Switching shuffle off puts the queue back in its original order (#8802) ([f1870d0](https://github.com/jrhubott/music-assistant-server/commit/f1870d0a0d6f4c04a205e8e84fd139cf0226a0b6))
- Fix "Play next", "Move to end" and "Remove" on a stopped queue (#8801) ([cb44ce0](https://github.com/jrhubott/music-assistant-server/commit/cb44ce03a109c408bd139a5addcbe3bcb2be22b4))
- Play each track of a genre only once (#8800) ([8d32867](https://github.com/jrhubott/music-assistant-server/commit/8d3286733acbefab3eec6e16c48333562eabd712))
- Keep saved queues longer than 30 days (#8798) ([75178a8](https://github.com/jrhubott/music-assistant-server/commit/75178a84c3224d44580eed07e56d93a72620beb4))
- Keep playlists in your Endless Mix when their service is briefly unavailable (#8791) ([a3d14cc](https://github.com/jrhubott/music-assistant-server/commit/a3d14cc94959f2dd045b1c1d22ae1d90fb6b58a8))
- Add tests that keep the queue's usage policy guards in place (#8814) ([06cf6fd](https://github.com/jrhubott/music-assistant-server/commit/06cf6fda0f520a1ba07fe8630d5457c3d768a172))
- Test that saved queues keep restoring after an upgrade (#8809) ([19a6f92](https://github.com/jrhubott/music-assistant-server/commit/19a6f92dab24d1b4af3abd0ba37f718aa65ffa3c))
- Tidy up the player queue tests (#8808) ([69af284](https://github.com/jrhubott/music-assistant-server/commit/69af284bcbfc3072af15ef6135935dd1d62b6760))
- Play the opening intro and first transition of an AI Radio show (#8773) ([2d23622](https://github.com/jrhubott/music-assistant-server/commit/2d23622f8bef9fbf3d6cd639bbf0bd6ffc345e6d))
- Hide the playback quality setting of Sendspin over Squeezelite (#8833) ([c6a0fb7](https://github.com/jrhubott/music-assistant-server/commit/c6a0fb7842f9d6bccca0e81042154567332e6f5b))
- ⬆️ Update music-assistant-frontend to 2.17.394 (#8829) ([5b5d365](https://github.com/jrhubott/music-assistant-server/commit/5b5d3651671295e20c3c4e2ef18b1768f2e424f9))
- ⬆️ Update music-assistant-models to 1.1.261 (#8830) ([622e4d7](https://github.com/jrhubott/music-assistant-server/commit/622e4d77be130a6c9a39ea447f4bc60643691650))
- Make the pause scenarios easier to read (#8828) ([c61a87e](https://github.com/jrhubott/music-assistant-server/commit/c61a87eb052db49e520905d0eed228997ec41f65))
- Make the group power-on scenarios easier to read (#8827) ([5185c6f](https://github.com/jrhubott/music-assistant-server/commit/5185c6ffd0e1c8e6d3f27fc7aeb870e23873a8ae))
- Make the smart plug scenarios easier to read (#8826) ([5b93de4](https://github.com/jrhubott/music-assistant-server/commit/5b93de4cee854a9f838725084b36c1f05240b417))
- …and more, see the compare link

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/6602aa42ab1e...11d29926c42c))

- Remove sidebar shortcuts to deleted items (#3611) ([488636d](https://github.com/jrhubott/music-assistant-frontend/commit/488636d3d90535368fbbe839254786d7e5e93db4))

## 2.11.0.dev202612090545

Built 2026-12-09 06:11 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/56b00981030a1b12c77f666fb3a325b60b824e6f) (56b009810)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/6602aa42ab1ec76726dc58417534a0dcc546fbc7) (6602aa42a)

### Server: no new commits

### Frontend: 113 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/ded1077e655a...6602aa42ab1e))

- Bring your browser's player back after Sendspin reloads (#3609) ([37685ce](https://github.com/jrhubott/music-assistant-frontend/commit/37685cec49592f66cc042ce33c606301cab33123))
- Show the log levels and Play & queue settings in columns on wide screens (#3602) ([ae48082](https://github.com/jrhubott/music-assistant-frontend/commit/ae480828077037e33e6468400115b2520b964050))
- Let a row of choice buttons fill its setting (#3603) ([783c4ac](https://github.com/jrhubott/music-assistant-frontend/commit/783c4acd63f2a53d74414b046b9a923aa0914ea2))
- Give the name of a setting the full width of its row (#3604) ([7cfc5d0](https://github.com/jrhubott/music-assistant-frontend/commit/7cfc5d07703e0c5542207bd5eca521357f14ea89))
- Lokalise translations update (#3596) ([7c39a96](https://github.com/jrhubott/music-assistant-frontend/commit/7c39a967717673b342660160fd3686c02219a618))
- Name each service in the detail page header on hover and focus (#3601) ([7289867](https://github.com/jrhubott/music-assistant-frontend/commit/72898672a1ef0bbef4afffef8569128689bcb238))
- Wake Bot-MArley's gate on pushes (#3597) ([cbcf64e](https://github.com/jrhubott/music-assistant-frontend/commit/cbcf64e68f76a664f503ac9a4601bb2e719188d8))
- Show the services in the detail page header as icons only (#3599) ([48b1f54](https://github.com/jrhubott/music-assistant-frontend/commit/48b1f5443de785e0eaf66abf195579dadf7d4b8c))
- Give Speaker sync a clearer, step-by-step look (#3600) ([40d8198](https://github.com/jrhubott/music-assistant-frontend/commit/40d8198979c56a1214f4c4334d07cdd6f47dabe8))
- Bump actions/setup-node from 7.1.0 to 7.2.0 (#3598) ([264ed86](https://github.com/jrhubott/music-assistant-frontend/commit/264ed86ed68a77d26cf5c10a5bbbc727be6e569d))
- Open a service's page from the provider icons in the banner (#3311) ([6a20744](https://github.com/jrhubott/music-assistant-frontend/commit/6a20744c67716337bfb927914444a91b9afd6dab))
- Add custom genre image upload and rendering (#2539) ([45bb114](https://github.com/jrhubott/music-assistant-frontend/commit/45bb1147a0d7e22f8933c366a8fecc46f2066940))
- Show each analysis module's progress like a background task (#3595) ([1097b59](https://github.com/jrhubott/music-assistant-frontend/commit/1097b59faa91173c62cc34b5ea1409effd9642ce))
- Fit the failed tracks list on every screen (#3594) ([3e94944](https://github.com/jrhubott/music-assistant-frontend/commit/3e9494459129a9abec270d02fd59a21a684d2807))
- Centre the status icon and badges in background task rows (#3593) ([a36a5a0](https://github.com/jrhubott/music-assistant-frontend/commit/a36a5a04a3eb5c4165d83a48f2148337407af8e5))
- Stop Vuetify painting secondary fills teal (#3591) ([f79092e](https://github.com/jrhubott/music-assistant-frontend/commit/f79092e6980a9aa97d02f24f0390719bbe08e79b))
- Remove unused InfoHeader and volume slider colour prop (#3589) ([38db2cc](https://github.com/jrhubott/music-assistant-frontend/commit/38db2ccc026aa732d5d84b3ea99f282d3a9cb284))
- Show a music source's stage the same way everywhere (#3590) ([a411522](https://github.com/jrhubott/music-assistant-frontend/commit/a411522a76e9f3696b2d3895b4ebfebc2b5dc218))
- Make amber and blue pills readable in light mode (#3592) ([afeabe5](https://github.com/jrhubott/music-assistant-frontend/commit/afeabe5f05592dcf13c108a261d89fb084c3b042))
- Use the primary blue for pills that showed up teal (#3588) ([e8fab93](https://github.com/jrhubott/music-assistant-frontend/commit/e8fab93dd47937b858f3c412669d6858d3281739))
- Rename Transfer queue to Move queue to (#3584) ([25bafc6](https://github.com/jrhubott/music-assistant-frontend/commit/25bafc60140d5147455ae72808ebaed8a28d1d8c))
- Show only what a music source is set up for in its labels and on empty library pages (#3587) ([06180a0](https://github.com/jrhubott/music-assistant-frontend/commit/06180a001d1f18a198052a3621a1256d4a21fc94))
- Let screen readers use the interface language (#3586) ([a8d4b20](https://github.com/jrhubott/music-assistant-frontend/commit/a8d4b20474ddf67d255ccc62fdce9fdefb94fd93))
- Give Tap & play its own page in your profile (#3585) ([9f9a684](https://github.com/jrhubott/music-assistant-frontend/commit/9f9a6846941aa92b0835c3d2c992fc5211891c36))
- Warn Guess the Song players to send their guess before time runs out (#3583) ([2e1bcb5](https://github.com/jrhubott/music-assistant-frontend/commit/2e1bcb5d348726cad202318a5474d1c264d513bb))
- Fit the Music Quiz finale podium on a phone held sideways (#3582) ([2208c11](https://github.com/jrhubott/music-assistant-frontend/commit/2208c119d5e793b30697860b274e169984b0e941))
- Make the Music Quiz award and stat icons easier to see in light mode (#3581) ([be62551](https://github.com/jrhubott/music-assistant-frontend/commit/be62551a4ec2e2cc6ef5b15bceb64433a9b40f08))
- Warn Music Timeline players to lock in before time runs out (#3568) ([d7e000e](https://github.com/jrhubott/music-assistant-frontend/commit/d7e000eecf54880b23da1ac53ad2ce8fade24602))
- Fit the Music Quiz finale on 960x540 TVs and phones (#3575) ([0be9086](https://github.com/jrhubott/music-assistant-frontend/commit/0be9086272df46fa6d42d5129e8d5b140c34943c))
- Make the Music Quiz green ticks and points easier to read in light mode (#3572) ([db70d27](https://github.com/jrhubott/music-assistant-frontend/commit/db70d2792c291d3fc4452a907f364d2a8593186f))
- Show covers in a queue that another user started (#3557) ([5d4286f](https://github.com/jrhubott/music-assistant-frontend/commit/5d4286f759f5687997d29b6fa3f67c1f5da0b3b8))
- Let decimal setting sliders move in finer steps (#3580) ([a894e2d](https://github.com/jrhubott/music-assistant-frontend/commit/a894e2dcf089902c23093bebf2c001c52bd888c1))
- Hide Troubleshoot for screens, lights and audio inputs (#3579) ([e1b0569](https://github.com/jrhubott/music-assistant-frontend/commit/e1b05694839e545fc0599fac4f51eb5869adb889))
- Hide the playback and DSP settings for screens, lights and audio inputs (#3578) ([d91a6f8](https://github.com/jrhubott/music-assistant-frontend/commit/d91a6f822bcfa2d67a2b81aee951dce267a17d6a))
- Hide the play button on live sources on touch, since a tap already plays them (#3577) ([dbb44ef](https://github.com/jrhubott/music-assistant-frontend/commit/dbb44efbe9a23952940c49b646ddbdd160eed746))
- Fix the group and volume panels opening on top of each other on phones (#3576) ([4235797](https://github.com/jrhubott/music-assistant-frontend/commit/423579732da91d8e404a8338595f6759be57fa7e))
- Choose in your profile what clicking an item does (#3566) ([7d7f560](https://github.com/jrhubott/music-assistant-frontend/commit/7d7f5601226dd5931a2d2f1687b3c9cadf436562))
- Skip the Music Quiz confetti when nobody scored (#3574) ([fecbfc2](https://github.com/jrhubott/music-assistant-frontend/commit/fecbfc211408b2591f957d74ab95f2ee136b9e2f))
- Use the right heading level on the Music Quiz status cards (#3573) ([72a6cd6](https://github.com/jrhubott/music-assistant-frontend/commit/72a6cd64abf0bdec06a9a8977fd106f96139cd83))
- Fit the Music Quiz TV finale on a 720p screen (#3570) ([bfd2801](https://github.com/jrhubott/music-assistant-frontend/commit/bfd28015ed370203f3e853c599ffbde66da59322))
- …and more, see the compare link

## 2.11.0.dev202612082024

Built 2026-12-08 20:45 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/56b00981030a1b12c77f666fb3a325b60b824e6f) (56b009810)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ded1077e655acf4f9d4788764d37b51ee23230f7) (ded1077e6)

### Server: 30 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/39058f658c0f...56b00981030a))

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
- Clear Sendspin artwork that belongs to another item (#8763) ([8e8cabb](https://github.com/jrhubott/music-assistant-server/commit/8e8cabba12f45a61257d02d2ab89d119ed92fa7c))
- Update Zvuk Music provider to v1.8.12: Reorder playlist tracks (PLAYLIST_TRACKS_MOVE) (#8749) ([cf2c59b](https://github.com/jrhubott/music-assistant-server/commit/cf2c59bb443b1d059b64039bdb5351b355856fae))
- Show the new position on Sendspin displays after a seek in an external source (#8762) ([51beeb9](https://github.com/jrhubott/music-assistant-server/commit/51beeb9295215a8d873241f823773020cea4999a))
- Local files: better titles, artists and track numbers for files without tags (#8756) ([d0ae480](https://github.com/jrhubott/music-assistant-server/commit/d0ae4802186ed32239c7187b3685f9a5533d1851))
- Show artist images in the statistics (#8750) ([47e2080](https://github.com/jrhubott/music-assistant-server/commit/47e20800c478afad88dd2191cc451ea4dff13f77))
- Keep syncing an Apple Music library when a rate limit follows a page that keeps timing out (#8758) ([83dde6a](https://github.com/jrhubott/music-assistant-server/commit/83dde6a3b488eda2a89df6a4e7b5b4110b449459))
- Lokalise translations update (#8757) ([7cb9fab](https://github.com/jrhubott/music-assistant-server/commit/7cb9fabd5cdb08cee73dc93dada08d761ec304aa))
- Make two timing-sensitive tests independent of machine load (#8743) ([fb8bc3b](https://github.com/jrhubott/music-assistant-server/commit/fb8bc3baf6868098e8166e6bc3c7b14feaf0418f))
- Connect a remote player to Sendspin once its session is signed in (#8755) ([52fa23a](https://github.com/jrhubott/music-assistant-server/commit/52fa23a25db14980bb9e397b3051aeac75bb1604))
- Test the audio format ffmpeg detects on a real file (#8739) ([eef3631](https://github.com/jrhubott/music-assistant-server/commit/eef363173addfc5cba56522d9bf44b883784fb7a))
- Make the WiiM and Sendspin position tests independent of machine load (#8744) ([5caa567](https://github.com/jrhubott/music-assistant-server/commit/5caa5673d774b8f0b42bf3ea3005e3be6ad5de89))
- Cast speakers show the right time after a seek or resume (#8754) ([695f1fb](https://github.com/jrhubott/music-assistant-server/commit/695f1fb968394379e0a410d6d158176afdd3758b))
- Name the half-second burst of a live source once (#8745) ([8ada063](https://github.com/jrhubott/music-assistant-server/commit/8ada063beb0ace01c5b840c1a9d2b97bc0d4d850))
- Make weak streams tests check the real code (#8742) ([6ed1c70](https://github.com/jrhubott/music-assistant-server/commit/6ed1c709b47ea1755e5d713b573007a3a8bc95c9))
- Report every replay of a track to its music service (#8741) ([905d22f](https://github.com/jrhubott/music-assistant-server/commit/905d22fbf393a05a0c24b0aeb51805090fc1469d))
- Describe how browsers and apps connect in the Sendspin README (#8751) ([08133c9](https://github.com/jrhubott/music-assistant-server/commit/08133c982159b80e030983029b41b247711b08b3))
- Make the shuffle and repeat buttons work on AirPlay screens such as the HomeView (#8747) ([6badb32](https://github.com/jrhubott/music-assistant-server/commit/6badb32aa39a564531ca20c40c8af603ab7671fe))
- Update airplay-cli to v0.5.24 (#8752) ([7549375](https://github.com/jrhubott/music-assistant-server/commit/7549375b502a0e5756a649fea71508089f0b6a51))
- Give a browser player's Sendspin controls only to users who may control players (#8510) ([44bc6bc](https://github.com/jrhubott/music-assistant-server/commit/44bc6bc0394c7bf7c2aaee03b4b0447036aecf9e))

### Frontend: no new commits

## 2.11.0.dev202612072151

Built 2026-12-07 22:12 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/39058f658c0fe7314d2c5476cabf35a8f0428a77) (39058f658)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ded1077e655acf4f9d4788764d37b51ee23230f7) (ded1077e6)

### Server: 25 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/1c3cbe12d436...39058f658c0f))

- Show each audiobook once when searching the library (#8748) ([c7e8a96](https://github.com/jrhubott/music-assistant-server/commit/c7e8a96451750614357bafc1b37612dcf7549e6c))
- Keep syncing an Apple Music library when one page keeps timing out (#8746) ([8b98609](https://github.com/jrhubott/music-assistant-server/commit/8b98609584bff8e6cd2bf6be5c8a355e72f82902))
- Bump `aiosendspin` to 13.0.0 and retune Hue, LIFX and WLED Lights Sync (#8740) ([416bc18](https://github.com/jrhubott/music-assistant-server/commit/416bc18e10f1d69d19595c00a409edcd96c93bbd))
- Raumfeld: default a room to FLAC instead of uncompressed WAV (#8736) ([65facb0](https://github.com/jrhubott/music-assistant-server/commit/65facb026e54888ad21542ed78d1b989a6895017))
- Local files: work out a missing album artist from the album's own tracks (#8720) ([05ad77a](https://github.com/jrhubott/music-assistant-server/commit/05ad77aa5f83fe20e6c6bdbc36311a39e5d5f127))
- Stop retrying an unreachable AirPlay speaker without end (#8737) ([0cf9f6f](https://github.com/jrhubott/music-assistant-server/commit/0cf9f6fa73a1dcdb76b209cbfa887d90a80134c8))
- Update FFmpeg to 9.0.3 (#8738) ([495a3a3](https://github.com/jrhubott/music-assistant-server/commit/495a3a3831fefe729c25eb34d3f9e9e9740de1f3))
- Start an AirPlay group without the speakers that fail to connect (#7970) ([abe7bc9](https://github.com/jrhubott/music-assistant-server/commit/abe7bc9378f3fac4e766f24da4351f73a3508aa0))
- Tidy up small repeats in the stream routes (#8735) ([f14b160](https://github.com/jrhubott/music-assistant-server/commit/f14b16060049506393917ed9c9b5a09c45f49e82))
- Tidy up how the server hands raw audio to AirPlay, Sendspin and Snapcast (#8734) ([2370b01](https://github.com/jrhubott/music-assistant-server/commit/2370b0116371676dcf6759c628047f41eadba49f))
- Check in one place whether a live source stream is still the one playing (#8733) ([99786ad](https://github.com/jrhubott/music-assistant-server/commit/99786ad2b51c8cffccc773030af26152e1d7262d))
- Tidy up the streams code and its tests (#8732) ([0027e23](https://github.com/jrhubott/music-assistant-server/commit/0027e2367ae7f751ddc1abbd082bfa500b870804))
- Move the code for live sources on a player into its own file (#8730) ([0221160](https://github.com/jrhubott/music-assistant-server/commit/0221160ff4a2c668cd3746c90527880883b30ef3))
- Give the bookkeeping of open stream requests its own file (#8729) ([b527d63](https://github.com/jrhubott/music-assistant-server/commit/b527d634cbd3b9e0fe46041529dd63f81e820958))
- Fix AcoustID's minimum match score being saved as 1.0 (#8665) ([29a1f3c](https://github.com/jrhubott/music-assistant-server/commit/29a1f3c7ad86feb94026f79f8930123fd1372c4c))
- Bring the streams documentation up to date (#8731) ([4a0e0ee](https://github.com/jrhubott/music-assistant-server/commit/4a0e0eecd6cda47b2f6211ca48e54d6610b3f997))
- ⬆️ Update music-assistant-models to 1.1.260 (#8728) ([ef735a6](https://github.com/jrhubott/music-assistant-server/commit/ef735a6a4e39f85c342ec1e4235e009e9fd79b24))
- ⬆️ Update music-assistant-frontend to 2.17.393 (#8727) ([61ab3cb](https://github.com/jrhubott/music-assistant-server/commit/61ab3cb6f42759eabd17b2d6e0483811d08ea280))
- Tidy up the single-track stream code (#8716) ([3b63d0d](https://github.com/jrhubott/music-assistant-server/commit/3b63d0d8ce17d754c64bad584962939967ee9789))
- End a continuous or live source stream cleanly when its encode fails (#8706) ([884a07b](https://github.com/jrhubott/music-assistant-server/commit/884a07b26d17a9450904b06173dc110338a37ed1))
- Add tests for three recent player fixes (#8726) ([d30d79c](https://github.com/jrhubott/music-assistant-server/commit/d30d79c76eea516f08b10cd7db6d28add25e6f47))
- Make the streaming tests check the real crossfade (#8725) ([5405c86](https://github.com/jrhubott/music-assistant-server/commit/5405c86606373a02517c1a3c6a3e327b8ea492c8))
- Report crossfaded tracks to Qobuz, Deezer and Yandex Music only when they play (#8723) ([44ac5fb](https://github.com/jrhubott/music-assistant-server/commit/44ac5fb44126c061cbc0a6e2d2dceb51d25fd7e0))
- Steadier radio titles when a station repeats its title or reconnects (#8722) ([96d7b90](https://github.com/jrhubott/music-assistant-server/commit/96d7b9056a2dd0cde0d52283b11ea75f05251f26))
- Move Spotify Connect playback to the player that selects it, at its position (#8690) ([0fdf3de](https://github.com/jrhubott/music-assistant-server/commit/0fdf3de6379c60210a2ab68944f91950324b5026))

### Frontend: no new commits

## 2.11.0.dev202612070047

Built 2026-12-07 01:11 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1c3cbe12d436bc6568505dbd7d5183ed9337c396) (1c3cbe12d)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ded1077e655acf4f9d4788764d37b51ee23230f7) (ded1077e6)

### Server: 42 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/3a843912ecc5...1c3cbe12d436))

- Add Vivid colors and Color hop options to Hue Party Auto ([4ce8339](https://github.com/jrhubott/music-assistant-server/commit/4ce833950fc32012a6114c886a02de870419baf7))
- Keep LinkPlay speakers playing in a group that uses AirPlay (#8718) ([a075021](https://github.com/jrhubott/music-assistant-server/commit/a075021d4a3cc5235bc0ed0a3622e2c1a3f06950))
- A wrong ISRC or MusicBrainz id in a file's tags no longer mixes up tracks and artists (#8704) ([31214d1](https://github.com/jrhubott/music-assistant-server/commit/31214d10f567a97891e13bc78f850a288b55c44c))
- Keep Internet Archive lookups on the Music Assistant proxy after a download error (switched off) (#8719) ([c7e362a](https://github.com/jrhubott/music-assistant-server/commit/c7e362a3635dcb84a9248b6bc16f314061593c16))
- Pace RadioBrowser requests (#8717) ([cf1206e](https://github.com/jrhubott/music-assistant-server/commit/cf1206ed441b58770e70dd75186e60ad1d8e1df2))
- Write each remaining crossfade rule once (#8707) ([048f77f](https://github.com/jrhubott/music-assistant-server/commit/048f77f205500454f76b64972c471d58432938e9))
- Warn only once about a Sonos speaker that keeps running out of audio (#8709) ([dd32bb8](https://github.com/jrhubott/music-assistant-server/commit/dd32bb80f75724406e8eb11f5bf2fbf5e41f1a0e))
- Move the choice how a queue item goes out into its own file (#8708) ([1a554e4](https://github.com/jrhubott/music-assistant-server/commit/1a554e4e2af69d25f1613051f9805c412e865a2b))
- Clean up the old way live sources like Spotify Connect played from the queue (#8698) ([2c8bc0b](https://github.com/jrhubott/music-assistant-server/commit/2c8bc0b8b6cfef0e111d37a78461ddd28a55c0b3))
- Split the continuous stream of a queue into small steps (#8703) ([c1699d4](https://github.com/jrhubott/music-assistant-server/commit/c1699d4ea1d780fb0bb2519c7e8cc8aab5a02c49))
- Show the right play time for radio on Sonos speakers (#8712) ([33334c6](https://github.com/jrhubott/music-assistant-server/commit/33334c6c0715ef35c1115ae8d500b1d79a5cdd53))
- Remove unused code from audio streaming (#8696) ([59fb84d](https://github.com/jrhubott/music-assistant-server/commit/59fb84da2ab9456b64ce24ef6d0c1642673216b3))
- Make the playback owner lookup a public players method (#8714) ([0c92e02](https://github.com/jrhubott/music-assistant-server/commit/0c92e020b4c0794494ab45b9576a2e53f0e5c554))
- Bump torchaudio from 2.11.0 to 2.11.1 (#7444) ([e6c1bbb](https://github.com/jrhubott/music-assistant-server/commit/e6c1bbba80b692f0b3b72dac9869c3a1d3f52926))
- Pace Phish.in requests and let background lookups wait out a used-up proxy budget (#8715) ([e5558f8](https://github.com/jrhubott/music-assistant-server/commit/e5558f8a0058be6ecaa3de51034be127476e36eb))
- Retry provider loads after a connection failure without a traceback (#6567) ([016a83f](https://github.com/jrhubott/music-assistant-server/commit/016a83fa074edb4570dec36cdd043cb6d682516f))
- Keep all user accounts when the login database can't be read at startup (#8713) ([6906439](https://github.com/jrhubott/music-assistant-server/commit/69064391a362b9f66f58d663e015d940c8438ec1))
- Report an external streaming session on a WiiM as the active source (#8233) ([c9d403a](https://github.com/jrhubott/music-assistant-server/commit/c9d403a39195ff44c0ceb54156a828be1d4eb4d5))
- Skip tracks with the Bose SoundTouch remote while Music Assistant plays (#8469) ([2f60b97](https://github.com/jrhubott/music-assistant-server/commit/2f60b9746c1e49b204a02029fffe1bb53af76cc1))
- Bump transformers from 5.23.0 to 5.25.1 (#8700) ([25e9459](https://github.com/jrhubott/music-assistant-server/commit/25e94596ca3733d75a077bf5e29aea19efd3364f))
- Bump mypy from 2.3.0 to 2.4.1 (#8701) ([864337b](https://github.com/jrhubott/music-assistant-server/commit/864337bd95a38809a2a163b384ec455e9b8f7136))
- Let a user with limited music sources start a live source from Home Assistant (#8710) ([0adbe87](https://github.com/jrhubott/music-assistant-server/commit/0adbe87bbe3bc11cc9f06b87cc124707361785d8))
- Fix an AirPlay test that made other tests fail at random (#8711) ([1166ea8](https://github.com/jrhubott/music-assistant-server/commit/1166ea853d0ab09b36fe2439ae7a584f22f6fffb))
- Let go of Spotify Connect and line-in sooner when a speaker stops on its own (#8694) ([61c1f57](https://github.com/jrhubott/music-assistant-server/commit/61c1f572c78dff62be2178252ad1c4d5f2da558c))
- Bump python-google-drive-api from 0.1.0 to 0.2.1 (#8610) ([69fe8dc](https://github.com/jrhubott/music-assistant-server/commit/69fe8dc88f7841324293b634a01cfde7453f866c))
- Parse podcast feeds in a worker thread (#8689) ([79200a2](https://github.com/jrhubott/music-assistant-server/commit/79200a24c7416a68fd8e24a635f183a7752787a2))
- Stop a live source right away, also while it plays no audio (#8692) ([c5b8991](https://github.com/jrhubott/music-assistant-server/commit/c5b899186c6b8893ff2b24cb2c48c026353f95fd))
- Hear a seek in the Spotify app right away on AirPlay speakers (#8144) ([cfe846e](https://github.com/jrhubott/music-assistant-server/commit/cfe846ee38ba24fce864defebd298f909efd0bc4))
- Show the release year of tracks in Music Assistant playlists (#8702) ([e967804](https://github.com/jrhubott/music-assistant-server/commit/e967804aa73144e0d71c1932f884acb2f8255bf2))
- Explain why explicit Apple Music tracks don't play (#8699) ([61133d8](https://github.com/jrhubott/music-assistant-server/commit/61133d8981913e0e7a4f09a84cd0ae4c28f0430a))
- Fix Alexa failing the first play after an idle gap (#8697) ([1272760](https://github.com/jrhubott/music-assistant-server/commit/1272760612b4da77b1b62c3ed5dabab9e53b7c66))
- Keep the cache when the library database is upgraded (#8695) ([527cb84](https://github.com/jrhubott/music-assistant-server/commit/527cb8465f83c9ea21ca1ad3c1faddf86b52232a))
- Ask MusicBrainz once per title when looking up a track by name (#8693) ([9cbbd5d](https://github.com/jrhubott/music-assistant-server/commit/9cbbd5d057e70984c8e800c26b2a56f2578aed9e))
- No server error when a speaker asks for a live source that is gone (#8681) ([c7740d7](https://github.com/jrhubott/music-assistant-server/commit/c7740d77d6c8c9a9ec69212daf0a13187935af7e))
- Clearer names in the streams code for the streams of a queue (#8682) ([46bc0a2](https://github.com/jrhubott/music-assistant-server/commit/46bc0a29915dbec47c9835228058b785c97dd5e2))
- Ask to switch to Spotify Soloist when Spotify refuses an account on librespot (#8666) ([65cf933](https://github.com/jrhubott/music-assistant-server/commit/65cf93390e056c4ccfc7e993eebb0ee25a92180a))
- Fix a MusicBrainz test that counted a repeated search (#8691) ([5eb49b9](https://github.com/jrhubott/music-assistant-server/commit/5eb49b9bcb1fddef6ad943a0802a4141d4bc48fc))
- Give a Sendspin speaker its own player again when it leaves a set during its setup (#8685) ([da64c39](https://github.com/jrhubott/music-assistant-server/commit/da64c395793cffb8e49b694121c02a75d290a26f))
- Keep playback smooth while large playlists are fetched from a music service (#8688) ([beb772f](https://github.com/jrhubott/music-assistant-server/commit/beb772ffdc1aed52998577d14e1dcb71ef778fe3))
- Run more of the real streams code in the stream route tests (#8687) ([4afc992](https://github.com/jrhubott/music-assistant-server/commit/4afc992905e895fd2be58d153bc7d8da6a1bd2ba))
- …and more, see the compare link

### Frontend: no new commits

## 2.11.0.dev202612061706

Built 2026-12-06 17:32 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/3a843912ecc55da52cd03e0c3cd11bb845e8c734) (3a843912e)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ded1077e655acf4f9d4788764d37b51ee23230f7) (ded1077e6)

### Server: 59 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/371139aec9ed...3a843912ecc5))

- Make two sentences in the streams README exact (#8684) ([028b41b](https://github.com/jrhubott/music-assistant-server/commit/028b41b20242445b268470a131c8f4f76ea291a0))
- Resume a single AirPlay speaker by itself when its stream drops (#8053) ([7af83bb](https://github.com/jrhubott/music-assistant-server/commit/7af83bbcf8b7fe9940452aee7f561adace00b23a))
- Cover repeat one in the streams tests (#8683) ([8cc1e6d](https://github.com/jrhubott/music-assistant-server/commit/8cc1e6d8d7d4bc21aa25ceefc3d05edd1f04ba30))
- Bump astral-sh/setup-uv from 10.4.0 to 10.4.2 (#8608) ([c159f3e](https://github.com/jrhubott/music-assistant-server/commit/c159f3e9982a6f430228b17a8a5ee9f9764c4ac1))
- Route Tidal catalog lookups through the Music Assistant proxy (switched off) (#8679) ([84f2aee](https://github.com/jrhubott/music-assistant-server/commit/84f2aeefc2631a4d269c24a038f77e4eb5789035))
- Release Spotify Connect when a speaker that streams over HLS is stopped (#8677) ([e8e3f47](https://github.com/jrhubott/music-assistant-server/commit/e8e3f47919af04bf0e7968a768625119694c6a81))
- Let Home Assistant browse music as the person using it (#8680) ([b30a27c](https://github.com/jrhubott/music-assistant-server/commit/b30a27c26eca1568f80d347a1a2e4f579a932589))
- squeezelite: show the current title and cover of a live stream on the player (#7941) ([60d6632](https://github.com/jrhubott/music-assistant-server/commit/60d66328a67390d7a9c0d0e4e3309c9843b86db0))
- Route TuneIn searches and station details through the Music Assistant proxy (switched off) (#8678) ([4ee4005](https://github.com/jrhubott/music-assistant-server/commit/4ee4005b74a854e2b950aa6e69e3abc4dec86168))
- Send squeezelite players set to mono, left or right one channel in a group (#8660) ([0540b00](https://github.com/jrhubott/music-assistant-server/commit/0540b00d4a38cb109ec586ffd9570c62294a0098))
- Bump chardet from 7.6.0 to 7.7.0 (#8611) ([4d172f8](https://github.com/jrhubott/music-assistant-server/commit/4d172f8451645b992d3231dac0639b67940fd489))
- Bump alexapy from 1.37.0 to 1.40.0 (#8609) ([0341466](https://github.com/jrhubott/music-assistant-server/commit/0341466d27b493f199734966537445bbc08cd8c2))
- Keep a sync group from pulling speakers back after its leader switches to TV (#8290) ([f3d5323](https://github.com/jrhubott/music-assistant-server/commit/f3d5323ab0703fdcad9f0942878dd1133173f89e))
- Add a party mode to Hue and LIFX Lights Sync (#8288) ([83f9909](https://github.com/jrhubott/music-assistant-server/commit/83f99093acdf5a8f094864ae7f45601819d6973f))
- Fix group tests that sometimes failed to start playing (#8675) ([193d1e4](https://github.com/jrhubott/music-assistant-server/commit/193d1e42c3bac2bdf5886d464e85c48aba958f6f))
- Pace live sources before ffmpeg, so a Spotify Connect skip plays sooner (#8537) ([25274d3](https://github.com/jrhubott/music-assistant-server/commit/25274d3aeffd0a64a02767dc4ecf50f3b4fef50c))
- Share the ffmpeg check and the encoder bypass of the stream tests (#8674) ([d9a5be1](https://github.com/jrhubott/music-assistant-server/commit/d9a5be18dcf735cde08ef1b8eea8759e837b55c0))
- Split the stream of a queue item into small steps (#8671) ([23b3d75](https://github.com/jrhubott/music-assistant-server/commit/23b3d75111b84d1c908cc3ba6264ce02d2b9aaf3))
- Let the provider proxy answer MusicBrainz lookups in one go (#8659) ([38156e8](https://github.com/jrhubott/music-assistant-server/commit/38156e8eb3af4b53f0f97fd3df625e38aa014a2b))
- Prepare the stream of a queue item in one step (#8654) ([93527a0](https://github.com/jrhubott/music-assistant-server/commit/93527a0bed14a41cd1ab3d9da92d079628fc7728))
- Route Internet Archive and Phish.in lookups through the Music Assistant proxy (switched off) (#8673) ([a6cfeb7](https://github.com/jrhubott/music-assistant-server/commit/a6cfeb7ef0b3320bc5ae13b0b089baabbf7a0789))
- Route RadioBrowser lookups through the Music Assistant proxy (switched off) (#8670) ([9fc5887](https://github.com/jrhubott/music-assistant-server/commit/9fc5887f07e848291202aed9a7525a0ebceeeb1f))
- Yield to the event loop while listing podcast feed episodes (#8672) ([0fdc679](https://github.com/jrhubott/music-assistant-server/commit/0fdc6797b677c6a7c1b13930a3d041f29daa7b6f))
- Route Last.fm recommendation lookups through the Music Assistant proxy (switched off) (#8669) ([d484a9c](https://github.com/jrhubott/music-assistant-server/commit/d484a9cda3e2ccd377fdc4635d2e2032ac4005e9))
- Align the VRT MAX tracklist with the audio that is served (#8625) ([8927847](https://github.com/jrhubott/music-assistant-server/commit/892784742f0f6720d46bd2e191ce2f32868d0543))
- Share the stream test helpers instead of importing them from other tests (#8668) ([f57572b](https://github.com/jrhubott/music-assistant-server/commit/f57572b6669b8d1504b0e0eb6ea1a4d343fedbaf))
- Route TheAudioDB lookups through the Music Assistant proxy (switched off) (#8667) ([cc457c4](https://github.com/jrhubott/music-assistant-server/commit/cc457c46348a6d2a99dd9728b3e8efdee2e6dd96))
- Find a VRT MAX station by the names other directories use (#8627) ([7901d87](https://github.com/jrhubott/music-assistant-server/commit/7901d87bd5434c10662f4b332d868f558b91a655))
- Add iHeartRadio playlists (#8282) ([b4e92cd](https://github.com/jrhubott/music-assistant-server/commit/b4e92cdd9161ca7ccdd445c106d899f147b6ef98))
- Show the fallback cover when an image's source is not loaded (#8613) ([d592ecb](https://github.com/jrhubott/music-assistant-server/commit/d592ecbf8013f4775c82635963acc9e5a3d98b59))
- Update the Hue Entertainment library to 0.6.1 (#8657) ([3a82d85](https://github.com/jrhubott/music-assistant-server/commit/3a82d8591a5e4dfefee3ef8282533b1a0472b1c0))
- Ignore playback buttons during announcements (#8643) ([b76b352](https://github.com/jrhubott/music-assistant-server/commit/b76b352ccd0b82e77e68f1f7f3f679112a543372))
- Serve the VRT MAX station logos at a rendition instead of full size (#8626) ([e397f62](https://github.com/jrhubott/music-assistant-server/commit/e397f620697b198f88eb5ca6f52e62cac5587439))
- Select and release a live source in one place for every player (#8615) ([f0c9787](https://github.com/jrhubott/music-assistant-server/commit/f0c978770c95433b0282704a131aa81bdaafc726))
- ⬆️ Update music-assistant-models to 1.1.259 (#8661) ([460ae8c](https://github.com/jrhubott/music-assistant-server/commit/460ae8cf3cc0723032761b05a6723246dc69054d))
- Only offer players that play audio in the player troubleshooter (#8664) ([2ddab9b](https://github.com/jrhubott/music-assistant-server/commit/2ddab9b6bf9a982a7872407c4889ce6ece5a9f08))
- Resolve the playback owner of a player in one place (#8591) ([fa91699](https://github.com/jrhubott/music-assistant-server/commit/fa91699cdcec631ae93f3e2c25105030fe319e80))
- Update airplay-cli to v0.5.23 (#8656) ([2dd93df](https://github.com/jrhubott/music-assistant-server/commit/2dd93df437005890e8ecefb970a108dc32260644))
- Describe Plex by what it plays: music, audiobooks and podcasts (#8662) ([5964735](https://github.com/jrhubott/music-assistant-server/commit/59647355965b5dac3308c26be94151bb74c731f1))
- Spotify lookups the proxy answers no longer wait their turn (#8646) ([8a3992e](https://github.com/jrhubott/music-assistant-server/commit/8a3992e701fe6abc35885afbd4a2f0d3c5be08d1))
- …and more, see the compare link

### Frontend: no new commits

## 2.11.0.dev202612060031

Built 2026-12-06 00:49 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/371139aec9ed5c4de4f7a957c11c4e2bcd1def6b) (371139aec)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ded1077e655acf4f9d4788764d37b51ee23230f7) (ded1077e6)

### Server: at least 243 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/1db37d4e22e7...371139aec9ed))

- Play each Spotify track in its own Soloist run (#8622) ([4035c57](https://github.com/jrhubott/music-assistant-server/commit/4035c575d8102861a31e1d012c639f0676901cb4))
- Make what clicking an item does a personal setting (#8635) ([6dca42e](https://github.com/jrhubott/music-assistant-server/commit/6dca42ea2c1d1145d72373a012113debc4ad8753))
- Remove the unused lyrics parameter of the TIDAL track parser (#8641) ([695d24e](https://github.com/jrhubott/music-assistant-server/commit/695d24e29df31c236223779cdca09904cd65821c))
- Don't count the saved power and mute of a squeezelite player as a user setting (#8640) ([46c1174](https://github.com/jrhubott/music-assistant-server/commit/46c11745bcb9daef7e0f6481e4c5b1d4fc490cac))
- Add a README for the WiiM provider (#8642) ([c3c2fe3](https://github.com/jrhubott/music-assistant-server/commit/c3c2fe37e7d73cfe7ff7c5569de2070b90b956ed))
- Make the streams README easier to read (#8638) ([83940fd](https://github.com/jrhubott/music-assistant-server/commit/83940fda653fcedf04e885a38db41f5b253f6d76))
- Fix center and rear channels of Sendspin line-ins with 3 or 4 channels (#8547) ([1c64474](https://github.com/jrhubott/music-assistant-server/commit/1c644745704e7a07a8d4802a582b80a961413867))
- Check a stream request for a queue in one shared step (#8631) ([a602b16](https://github.com/jrhubott/music-assistant-server/commit/a602b163c95e993ba43e4966970bf4351e2abcd3))
- Squeezelite: offer the mute to Music Assistant again and keep it (#8528) ([9035c54](https://github.com/jrhubott/music-assistant-server/commit/9035c54a55afcff6dfd7c7271ffd7c085281e5d6))
- Use the saved streaming mode of an AirPlay speaker whose AirPlay 2 record arrives late (#8284) ([2e9d0e5](https://github.com/jrhubott/music-assistant-server/commit/2e9d0e5275dca8db8e18609259ba6c2ec4b8c44b))
- TIDAL: Switch getting lyrics to TIDAL's official OpenAPI (#8594) ([f6c37aa](https://github.com/jrhubott/music-assistant-server/commit/f6c37aada44083cd0d3fa260024a23613561c1b6))
- Reach an artist's older releases on Deezer by scrolling past the newest 100 (#8634) ([1961613](https://github.com/jrhubott/music-assistant-server/commit/1961613a8c9a1e6f9491e17e27d68431e57ce014))
- Give the list of kept streams its own file and names that fit (#8616) ([e3e4a33](https://github.com/jrhubott/music-assistant-server/commit/e3e4a33d0e948d45638dce19d696561740c6d8b8))
- Share the crossfade size and mode rules between the two queue streams (#8628) ([ee95169](https://github.com/jrhubott/music-assistant-server/commit/ee9516925f62571451f7517f982b65f0cc0f0ea1))
- Move the radio station code into its own file (#8623) ([30e10d0](https://github.com/jrhubott/music-assistant-server/commit/30e10d00a2a999b7020da73b4124dab706d11ae4))
- One rule for crossfading a single track, for every player (#8624) ([5c5d244](https://github.com/jrhubott/music-assistant-server/commit/5c5d24478fb700ef7becce2452f933bb11acea2b))
- Move the choice of which copy of a track plays into its own file (#8614) ([ff484e2](https://github.com/jrhubott/music-assistant-server/commit/ff484e23d42b1b939c4d251d74a5c631449d4520))
- Fix crossfades ending up shorter than set on players that get one continuous stream (#8603) ([34eb3e5](https://github.com/jrhubott/music-assistant-server/commit/34eb3e5f76a5c1f188668c4c207224767427722d))
- Keep the numbers that pace a stream together in one place (#8602) ([40643ad](https://github.com/jrhubott/music-assistant-server/commit/40643adf302724274bdeb8279bc6629574873a58))
- Alexa: send the player id and track timing to the skill (#8252) ([424b0b8](https://github.com/jrhubott/music-assistant-server/commit/424b0b8a8e8b467f15f481ed3cd7673a6420532d))
- Clear stale Chromecast playback after reconnect (#8590) ([63af14c](https://github.com/jrhubott/music-assistant-server/commit/63af14c139c31b58b2da277101ef3d6f38512682))
- Make the radio title timing test independent of how fast it runs (#8633) ([b08af3d](https://github.com/jrhubott/music-assistant-server/commit/b08af3d1a545f6fe0c31999f25cb586f2e0d063a))
- Crossfade the first songs from Spotify and YouTube Music on Sendspin players (#8596) ([2e98b97](https://github.com/jrhubott/music-assistant-server/commit/2e98b9716b0060d8ec2bbdbf36f9d2f360e4ace4))
- ⬆️ Update music-assistant-frontend to 2.17.391 (#8630) ([4ff0228](https://github.com/jrhubott/music-assistant-server/commit/4ff02283a605390bec949803ce6ad733af8617a6))
- Stop offering Sendspin on a Cast speaker that can't start it (#8585) ([8d7b9d2](https://github.com/jrhubott/music-assistant-server/commit/8d7b9d28180e8f758086d638395facfbb7f4734c))
- Keep a fixed group playing while one of its speakers plays an announcement (#8592) ([42f85e3](https://github.com/jrhubott/music-assistant-server/commit/42f85e336b807d9418b2c291b63a675fbe7c2807))
- Bump `aiosendspin` to 12.1.1 to stop losing a sample when audio is resent (#8503) ([17575bb](https://github.com/jrhubott/music-assistant-server/commit/17575bbcf71735358da741cb5b2856ad0061db16))
- Show the current image of library items in recently played lists (#8588) ([7376f4d](https://github.com/jrhubott/music-assistant-server/commit/7376f4d5da773043f0cd635ffba7b7c73b420369))
- Faster playlist migration with Prefer local: skip streaming searches for songs found locally (#8612) ([9818c9b](https://github.com/jrhubott/music-assistant-server/commit/9818c9bdd6ecfdf714e903c68909f6c65b4fa3ea))
- Keep a used-up proxy budget from holding back a provider's other requests (#8606) ([a373175](https://github.com/jrhubott/music-assistant-server/commit/a373175d6a4c7694e58b65f286692363be792b27))
- Follow the volume and playback of an Apple HomeView (#8593) ([0b073a0](https://github.com/jrhubott/music-assistant-server/commit/0b073a04d8e19e4fd565b8b53f3ee9500680bb72))
- Mask decryption keys and cookies in ffmpeg's verbose log lines (#8619) ([3105ac4](https://github.com/jrhubott/music-assistant-server/commit/3105ac4bfeab59d2fd20e16829a5206aa548f345))
- Find the next playlist song from an album saved without an artist (#8548) ([41ccd77](https://github.com/jrhubott/music-assistant-server/commit/41ccd77ff5955fe4416b588858d6e603e9a01a07))
- Explain the stream pacing and the other usage policy guards in the streams README (#8620) ([5de8ee1](https://github.com/jrhubott/music-assistant-server/commit/5de8ee1a9cce960c01a46d82cf9c3d00bf7467d1))
- Wake Bot-MArley's gate on pushes (#8621) ([fb2da0f](https://github.com/jrhubott/music-assistant-server/commit/fb2da0fdaa94d75db5d57398e1a0259275210b63))
- Fix some radio stations, like BBC from TuneIn, stopping after a few minutes (#8575) ([7f72abb](https://github.com/jrhubott/music-assistant-server/commit/7f72abb9247f3220d5f4ababb4e73df2ee3b609b))
- Show the current cover when a provider changes an album or track image (#8617) ([add4f45](https://github.com/jrhubott/music-assistant-server/commit/add4f45861805387d0275099144c9169b96a9043))
- Add tests for a live source that plays as a queue item (#8604) ([8dcd8f4](https://github.com/jrhubott/music-assistant-server/commit/8dcd8f4aee18999f931bb99668b23e6f85cd0e1a))
- Show the title of a radio stream when the listener hears it (#8527) ([bfcbf98](https://github.com/jrhubott/music-assistant-server/commit/bfcbf9827dc54ebab29b1dfcf3c5dd1dc81447bb))
- Tell clients when the server CPU is unsupported (#8600) ([54dec31](https://github.com/jrhubott/music-assistant-server/commit/54dec313046ce8fadde2ac435d9650954721285c))
- …and more, see the compare link

### Frontend: no new commits

## 2.11.0.dev202612040835

Built 2026-12-04 09:01 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ded1077e655acf4f9d4788764d37b51ee23230f7) (ded1077e6)

### Server: no new commits

### Frontend: 85 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/4df6b6e0d3d9...ded1077e655a))

- Show links in the credits of a community provider (#3408) ([e72c947](https://github.com/jrhubott/music-assistant-frontend/commit/e72c94794ae132e6cadeb9c400b1dc1ef3c1f8ef))
- Show a podcast's episode count from the server (#3373) ([057bdf2](https://github.com/jrhubott/music-assistant-frontend/commit/057bdf2fcb3e1120d75ca0f532f093d587e6baa8))
- Fix the new sync group dialog hiding speakers depending on which one is picked first (#3403) ([07d3b83](https://github.com/jrhubott/music-assistant-frontend/commit/07d3b83e86b9b1bcdd35968ecfb66f89a96cfa6a))
- Show the automatic volume normalization by its new name (#3490) ([b53bf51](https://github.com/jrhubott/music-assistant-frontend/commit/b53bf51489cef9d42255531bab9ebeda055b28f3))
- Lock the weekday checkboxes while a task schedule is saving (#3483) ([06e577c](https://github.com/jrhubott/music-assistant-frontend/commit/06e577c5ad9985ded0cd989aae261c5b8cf3012d))
- Stop a long-press on a list row from also opening the row (#3485) ([a4fe1e7](https://github.com/jrhubott/music-assistant-frontend/commit/a4fe1e7666f35910bd2dfa3935c784b6e05ed2f0))
- Show long player names as far as they fit (#3486) ([62ae113](https://github.com/jrhubott/music-assistant-frontend/commit/62ae1131ec8a68ec327a2c5f8f95443c582a2792))
- Select a playlist track by clicking its row in selection mode (#3488) ([c474e34](https://github.com/jrhubott/music-assistant-frontend/commit/c474e34c3f34802979045fd9412094a304ae7b94))
- Remove unused stubs from the player settings test (#3489) ([f9a37fb](https://github.com/jrhubott/music-assistant-frontend/commit/f9a37fb0f7c012f7a6a92f48d1f72a270415e2e0))
- Remove sidebar icon size rules that never apply (#3487) ([1d821c0](https://github.com/jrhubott/music-assistant-frontend/commit/1d821c054ced92568e54bebfef6ce20dc4764bd8))
- Line up the detail page back button with the menu button (#3484) ([4c4a307](https://github.com/jrhubott/music-assistant-frontend/commit/4c4a307c9cb92b797dcd2583ac00ef3205e037c7))
- Lay out the party screen with utility classes (#3482) ([01739ca](https://github.com/jrhubott/music-assistant-frontend/commit/01739ca7f10e1a9e1a9588734b4b737753ed8f63))
- Make the Import playlist source checkboxes work again (#3479) ([1974cc7](https://github.com/jrhubott/music-assistant-frontend/commit/1974cc7dc843b5db5274c0329d535b57a6658de4))
- Make the label on warning buttons easier to read (#3478) ([7a48156](https://github.com/jrhubott/music-assistant-frontend/commit/7a4815623c98f8fc499e95acab934da6608b4cba))
- Use the warning colour for warning messages (#3477) ([b322123](https://github.com/jrhubott/music-assistant-frontend/commit/b322123b87ef8cc64f112f59214dd996244a6114))
- Guest role details and dashboards no longer offer what a guest can't do (#3475) ([fdd5fca](https://github.com/jrhubott/music-assistant-frontend/commit/fdd5fca8f3bc6294a23e67594c0a6172b2c49f78))
- Show the page you are on at the end of the breadcrumb trail (#3472) ([3e24a18](https://github.com/jrhubott/music-assistant-frontend/commit/3e24a1893ef2984666bdf0e5698379e809c9143d))
- Keep toasts above the player bar and navigation on phones and tablets (#3459) ([e274e8f](https://github.com/jrhubott/music-assistant-frontend/commit/e274e8f0a7b301bd0e6a72463384bdcb8662754c))
- Let the disabled player banner fit on a phone (#3465) ([aa65f1f](https://github.com/jrhubott/music-assistant-frontend/commit/aa65f1f80c58363c507721808d010a7670d93769))
- Fix the failing overflow menu test on main (#3476) ([15ed6e1](https://github.com/jrhubott/music-assistant-frontend/commit/15ed6e1a6e1a4e1d057460a5cb72328a16e1ec5d))
- Keep track titles and artists visible while selecting items (#3461) ([cda9a23](https://github.com/jrhubott/music-assistant-frontend/commit/cda9a230fefeb60d0499140ca8cc6a4e1e87e0a4))
- Line up the Artists and Genres labels in the main menu (#3469) ([f2b00ee](https://github.com/jrhubott/music-assistant-frontend/commit/f2b00eea0552e19f43a90702c3eb8a22ad66b55d))
- Keep menus and popovers off the screen edge (#3470) ([1d8bfe9](https://github.com/jrhubott/music-assistant-frontend/commit/1d8bfe9988ef20405211c666aa7d10769d660807))
- Say where a problem report about a community provider goes (#3474) ([34a37d2](https://github.com/jrhubott/music-assistant-frontend/commit/34a37d26fd2e040432dd7e4da60dadafc635de86))
- Keep the search Sources picker in view on a phone (#3473) ([c28fc9c](https://github.com/jrhubott/music-assistant-frontend/commit/c28fc9c423091b1028a936ca89676b912fc8f837))
- Keep the kind of player with its dot in the player header (#3452) ([0a67a27](https://github.com/jrhubott/music-assistant-frontend/commit/0a67a273e6d5437c083093385a1a3f7f0305aeb7))
- Line up the end of every control in settings forms (#3449) ([d21646b](https://github.com/jrhubott/music-assistant-frontend/commit/d21646b2bf4328132a31c4faf7ca48534cb93906))
- Use pill tabs for users and audiobooks (#3471) ([0a3d66f](https://github.com/jrhubott/music-assistant-frontend/commit/0a3d66f97f6e05bfe1fbda609dd42eda49642bad))
- Left-align the help text in the Import playlist dialog on phones (#3457) ([cd5a453](https://github.com/jrhubott/music-assistant-frontend/commit/cd5a453f2d4dbd538aa2be83165944fbc1f57293))
- Show where other versions come from in their subtitle on a phone (#3460) ([875fa92](https://github.com/jrhubott/music-assistant-frontend/commit/875fa920ada80e8725be842cc7c14cbd2cf4e509))
- Fit the failed tracks list on a phone (#3458) ([9cf0847](https://github.com/jrhubott/music-assistant-frontend/commit/9cf0847b1879f05908e15023713646e6fc66429a))
- Keep the party screen clear of the player bar and top bar on a phone (#3462) ([5e4689a](https://github.com/jrhubott/music-assistant-frontend/commit/5e4689a16fdfa89632a959d03d040daa49ace850))
- Give the Discover warning banners the page width on a phone (#3463) ([ef118ce](https://github.com/jrhubott/music-assistant-frontend/commit/ef118ce316905a775b73ab8e4b44c06edace12b2))
- Let the audiobook chapter list fit the queue on a short phone (#3464) ([9735c1b](https://github.com/jrhubott/music-assistant-frontend/commit/9735c1b585676e6ca0f575a0000f829b42b89055))
- Keep settings text readable beside its button on a phone (#3466) ([51d89a1](https://github.com/jrhubott/music-assistant-frontend/commit/51d89a17f6a3360255462222346aef5fa6a6033e))
- Give output protocol settings the full width on a phone (#3468) ([d6989d7](https://github.com/jrhubott/music-assistant-frontend/commit/d6989d77f011bf6abdc4abc0a03d252f4ec57640))
- Keep the item count visible next to long list titles (#3467) ([9fc0ed1](https://github.com/jrhubott/music-assistant-frontend/commit/9fc0ed13d732dffc8302c90d7a63a3ed85b2f84f))
- Keep the Statistics back arrow beside the title on a small phone (#3453) ([fee8e69](https://github.com/jrhubott/music-assistant-frontend/commit/fee8e6936b9a8347d243be75ca1e382d82f284a5))
- Stack the party and quiz confirm buttons on a phone like other dialogs (#3455) ([24378fa](https://github.com/jrhubott/music-assistant-frontend/commit/24378fa5ecb43d3e3d02924d4f61a13c24c2130d))
- Wrap the sign-in footer evenly on a small phone (#3454) ([48f9a21](https://github.com/jrhubott/music-assistant-frontend/commit/48f9a2127444af4dc65603c53f7af368acda44e4))
- …and more, see the compare link

## 2.11.0.dev202612031321

Built 2026-12-03 13:38 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4df6b6e0d3d955d4e165a50358c89791b2204c70) (4df6b6e0d)

### Server: no new commits

### Frontend: 14 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/ade2c704484b...4df6b6e0d3d9))

- Keep every settings form in step with the server the same way (#3405) ([e195090](https://github.com/jrhubott/music-assistant-frontend/commit/e19509049634795d69abd4dec417f1281201deb8))
- Show the crossfade button as unavailable when the player can not crossfade (#3404) ([92cc73d](https://github.com/jrhubott/music-assistant-frontend/commit/92cc73d2dde9db3b7db5108c56eced1399af5acb))
- Open Sendspin Sync from the troubleshooter's out of sync step (#3400) ([1b098f8](https://github.com/jrhubott/music-assistant-frontend/commit/1b098f8049e45904c8e47b554753de12e9ab2897))
- Fix several cramped layouts on phones (#3392) ([73480ed](https://github.com/jrhubott/music-assistant-frontend/commit/73480ed178c21b208dc277e1867ef53d4a53f63b))
- Fix a false "Unsaved changes" bar and outdated values on settings pages (#3395) ([72cb1b9](https://github.com/jrhubott/music-assistant-frontend/commit/72cb1b9397a959da263429e4b315029d15e5a52c))
- Set up the provider a provider needs first, and offer what builds on it (#3398) ([6f583f6](https://github.com/jrhubott/music-assistant-frontend/commit/6f583f6ece65c10d2d6f95fcdda82863d54d4dfe))
- Show a read-only choice without the default marker (#3399) ([082a0ac](https://github.com/jrhubott/music-assistant-frontend/commit/082a0ac35ac264b815f5f5aa05c90cc226fad514))
- Add the Sendspin Sync page to line up speaker timing (#3277) ([add0831](https://github.com/jrhubott/music-assistant-frontend/commit/add0831f61bb1d5f6b54f15a417e3ee961506f14))
- Describe a problem in your own words in the troubleshooter (#3397) ([763a781](https://github.com/jrhubott/music-assistant-frontend/commit/763a7814b9c2f3e9f62a808ef439912bd436e8bd))
- Troubleshoot players, music sources and plugins from the settings (#3394) ([511d35e](https://github.com/jrhubott/music-assistant-frontend/commit/511d35ee400f65815dd682e1cfd2f06aaca93deb))
- Match the reconnect footer icon to its caption in dark mode (#3390) ([53f889a](https://github.com/jrhubott/music-assistant-frontend/commit/53f889ab98a61067454836bb422860d7f29d7aa0))
- Ask before running destructive settings actions (#3391) ([f02d67a](https://github.com/jrhubott/music-assistant-frontend/commit/f02d67acb9adaf8af6a0ffcde4124c0e71524b2c))
- Lokalise translations update (#3376) ([0173ab3](https://github.com/jrhubott/music-assistant-frontend/commit/0173ab3ff399f2825231f5c7c3859c1712d133e0))
- Add a troubleshooter for playback problems to a player's settings (#3389) ([0439345](https://github.com/jrhubott/music-assistant-frontend/commit/043934510af28b8e7fec7fb021fc642430e2726e))

## 2.11.0.dev202612021049

Built 2026-12-02 11:09 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ade2c704484bafe961a6e984326c04f3f2c83792) (ade2c7044)

### Server: no new commits

### Frontend: 13 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/aaabdb86db9a...ade2c704484b))

- Bump marked from 18.2.1 to 18.3.0 (#3377) ([8d70fc5](https://github.com/jrhubott/music-assistant-frontend/commit/8d70fc585f0e0e4fc382bf123ea116116ae92af4))
- Bump dompurify from 3.4.17 to 3.5.0 (#3381) ([29c46c3](https://github.com/jrhubott/music-assistant-frontend/commit/29c46c3516331e6f0a3ffa28e574314a3ddc7727))
- Bump @vue/test-utils from 2.5.1 to 2.6.0 (#3382) ([9dbe8a3](https://github.com/jrhubott/music-assistant-frontend/commit/9dbe8a39598a6e9264f6d28aa788149d598d530e))
- Bump vite from 8.3.8 to 8.4.0 (#3384) ([503b858](https://github.com/jrhubott/music-assistant-frontend/commit/503b85880066e97ba14a8b73c2f8719101685173))
- Bump typescript-eslint from 8.73.0 to 8.74.0 (#3379) ([53157ce](https://github.com/jrhubott/music-assistant-frontend/commit/53157ce504c93757f4212a673551debc9d6ae8fd))
- Bump eslint from 10.15.0 to 10.16.0 (#3383) ([cf7214d](https://github.com/jrhubott/music-assistant-frontend/commit/cf7214d3a3ee95c787a38a37a125389dbc370518))
- Bump @tanstack/vue-form from 1.33.5 to 1.33.6 (#3378) ([c917ed2](https://github.com/jrhubott/music-assistant-frontend/commit/c917ed2fbe40e8b2378e25fe13de4b201f156e45))
- Bump vue-i18n from 11.4.23 to 11.4.24 (#3386) ([f2a8f31](https://github.com/jrhubott/music-assistant-frontend/commit/f2a8f31808344a994662dabf452bc51ebb0b9c15))
- Bump lint-staged from 17.6.1 to 17.6.2 (#3385) ([5f4b4d7](https://github.com/jrhubott/music-assistant-frontend/commit/5f4b4d701d43e99be3d617613787a0b76529cb32))
- Show "Add to the mix" when the queue plays a mix (#3388) ([d718f37](https://github.com/jrhubott/music-assistant-frontend/commit/d718f3790f773fa5e66e0bb4e894e1a85cb7525c))
- Display disc subtitles in album track headings (#3375) ([d393e9a](https://github.com/jrhubott/music-assistant-frontend/commit/d393e9aa62f6a15b96208e041a8ab64f1de02cc5))
- Make the header of a player's settings page compact on a phone (#3387) ([8690dca](https://github.com/jrhubott/music-assistant-frontend/commit/8690dcab52c82856f62821f9880bedf09d7b0a11))
- Make the header of a provider's settings page compact on a phone (#3374) ([614903a](https://github.com/jrhubott/music-assistant-frontend/commit/614903abd5886e3dd8175e6e9f4b59872faada86))

## 2.11.0.dev202611302231

Built 2026-11-30 22:58 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/aaabdb86db9af59d451355e9766dfd0b6ae91ab5) (aaabdb86d)

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/9a4c9814f48a...aaabdb86db9a))

- Pick the right plural form in background task schedule labels (#3372) ([bbdc41f](https://github.com/jrhubott/music-assistant-frontend/commit/bbdc41f97239440d21c9801439233909211faafe))

## 2.11.0.dev202611291748

Built 2026-11-29 18:12 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/9a4c9814f48a06f24591ff95cddc42ce73076190) (9a4c9814f)

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/784aa9048c3e...9a4c9814f48a))

- Playback quality: a shorter format line in the audio chain (#3371) ([5469cb9](https://github.com/jrhubott/music-assistant-frontend/commit/5469cb98029116c8ce2455295d332d14827cea37))

## 2.11.0.dev202611281856

Built 2026-11-28 19:23 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/784aa9048c3eb702870ca40d6e41f3a5421c5794) (784aa9048)

### Server: no new commits

### Frontend: 10 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/ee7ca9c41c72...784aa9048c3e))

- Playback quality: friendly names in the audio chain (#3368) ([80bdc33](https://github.com/jrhubott/music-assistant-frontend/commit/80bdc334e52b9b190ab5fcf94ba63e811784a25a))
- Give the DSP page the same header as the other player settings pages (#3364) ([e764f0d](https://github.com/jrhubott/music-assistant-frontend/commit/e764f0d5ed6061c6e254db8f4544652b3ef5d134))
- Keep the add button visible on phones in settings lists (#3366) ([d5a93ec](https://github.com/jrhubott/music-assistant-frontend/commit/d5a93ec08178ff19dbdb8f2b16212a115ecd599e))
- Make the header of a settings page compact on a phone (#3367) ([7272d1f](https://github.com/jrhubott/music-assistant-frontend/commit/7272d1f62e2a514ec41660e2b67d2a39bca69b1d))
- Fix the Music Quiz dashboard on older Cast receivers (#3345) ([24b245f](https://github.com/jrhubott/music-assistant-frontend/commit/24b245f461adb24e1e60e00df813a6b9d9522029))
- Anchor long-press menus to the touch position (#3362) ([f481a47](https://github.com/jrhubott/music-assistant-frontend/commit/f481a47827798aa67dd79127730203e43744de91))
- Fix the Start setup button of a player overlapping the status icon on a phone (#3365) ([3700367](https://github.com/jrhubott/music-assistant-frontend/commit/3700367daa091815f9da484eb63aafb8b0ef819a))
- Fix settings pages claiming unsaved changes after jumping from another one (#3363) ([f680ff4](https://github.com/jrhubott/music-assistant-frontend/commit/f680ff44546b6b2d7d55f4692c51a305306c64b0))
- Allow moving and removing the next track on Sendspin players (#3326) ([57e83bd](https://github.com/jrhubott/music-assistant-frontend/commit/57e83bde9f77db2829539600d7393c6197ba9622))
- Fix settings pages being cut off after scrolling past the end (#3361) ([d753d81](https://github.com/jrhubott/music-assistant-frontend/commit/d753d81a6346bd789ece686707129c7253b65382))

## 2.11.0.dev202611271857

Built 2026-11-27 19:23 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ee7ca9c41c721eed1d09d6a4f2c17e49d64d8b73) (ee7ca9c41)

### Server: no new commits

### Frontend: 24 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e7715ffb7420...ee7ca9c41c72))

- Add a combobox component and use it in the link alias dialog (#3089) ([14711b6](https://github.com/jrhubott/music-assistant-frontend/commit/14711b6f538c6bc1d145bd10bde5342d3c228638))
- Ignore the release of the press that opened the item menu (#3349) ([190e5ff](https://github.com/jrhubott/music-assistant-frontend/commit/190e5ffa429c15788a7720dfa1c044d847ffb482))
- Update the Web player to sendspin-js 6.1.0 (#3346) ([05581f8](https://github.com/jrhubott/music-assistant-frontend/commit/05581f834def8ad57f35abd0097f63f43329566c))
- Save the diagnostics settings and log levels from one save bar (#3359) ([b00dadf](https://github.com/jrhubott/music-assistant-frontend/commit/b00dadf0404aaeb27d595678b743cc4f593ca26d))
- Leave out the section heading when a settings form has only one section (#3358) ([17a8bde](https://github.com/jrhubott/music-assistant-frontend/commit/17a8bdebdd21f8b16369e6707141786a1d1ba570))
- Tidy up the header of a player's settings page (#3357) ([6922b11](https://github.com/jrhubott/music-assistant-frontend/commit/6922b11427f67692f855ddd630befeb2bff1b151))
- Move what clicking or playing an item does to its own Tap & play settings page (#3356) ([a5f3254](https://github.com/jrhubott/music-assistant-frontend/commit/a5f32545c34c70804943f130b47d57257e8ffd37))
- Add a group player from one dialog (#3355) ([b0a7807](https://github.com/jrhubott/music-assistant-frontend/commit/b0a7807758033e9a23e9bb9d4c2540b34acd662a))
- Save settings from one bar at the bottom of the page (#3354) ([da2aade](https://github.com/jrhubott/music-assistant-frontend/commit/da2aade1145d71d46997108a0314b4edc75e746e))
- Give a player's output protocols and player controls their own settings pages (#3352) ([8661cae](https://github.com/jrhubott/music-assistant-frontend/commit/8661caea943903174936c52a77cc483dce8d70b0))
- Choose Standard or Expert in your profile, and keep Standard simpler (#3353) ([98f630a](https://github.com/jrhubott/music-assistant-frontend/commit/98f630ae7b4d0a7804db2fedd1e98d71dbc97525))
- Keep the links in the Marketplace details together and send Get help to a community provider's issues (#3350) ([dfc3b9e](https://github.com/jrhubott/music-assistant-frontend/commit/dfc3b9e8d9c9ffa4b9a0aa6be467d986e5b32a4c))
- Wrap long option descriptions in settings dropdowns (#3351) ([a361012](https://github.com/jrhubott/music-assistant-frontend/commit/a361012aac2350b62e2dc700181ab7195d2bd626))
- Add some setup wizard UI/UX improvements (#3342) ([1a18bbe](https://github.com/jrhubott/music-assistant-frontend/commit/1a18bbeddd8026997fa238c7c71238df134b2b49))
- Unify the media detail page headers (#3290) ([665207f](https://github.com/jrhubott/music-assistant-frontend/commit/665207f051a1b9c82905a68182f78a141c626fc0))
- Move the config sliders, checkboxes and action buttons to shadcn-vue (#3336) ([148a10c](https://github.com/jrhubott/music-assistant-frontend/commit/148a10cfd68aa50edbaee601e2334f6f2a966f42))
- Move the config list of text values to the shadcn-vue tags input (#3340) ([4d43c4a](https://github.com/jrhubott/music-assistant-frontend/commit/4d43c4acf7338977ca6628258e27528b1a74d327))
- Move the config text, number and password fields to shadcn-vue (#3339) ([3530412](https://github.com/jrhubott/music-assistant-frontend/commit/3530412416defe6c5b8076fcf1fbc502b3d317d0))
- Move the config dropdowns to the shadcn-vue select (#3338) ([712b59c](https://github.com/jrhubott/music-assistant-frontend/commit/712b59cbdd7024a9e70b0ce082fe9cc5baf3dcab))
- Add config form validation and move the unsaved-changes dialog to shadcn-vue (#3337) ([b5f95bf](https://github.com/jrhubott/music-assistant-frontend/commit/b5f95bf148609b0bdeef3add4a8cc12d6589e2d5))
- Show music sources in a list with columns, or as Marketplace cards (#3348) ([0b0e357](https://github.com/jrhubott/music-assistant-frontend/commit/0b0e3577b89ccaf9e68959d2f8ec2b4dc2ff4f20))
- Browse the Marketplace from one toolbar, with smaller cards (#3347) ([9c26c6d](https://github.com/jrhubott/music-assistant-frontend/commit/9c26c6dcaca457704f0778d7490d9c97035f37e1))
- Open the top hit when you press Enter in search (#3334) ([2c86b12](https://github.com/jrhubott/music-assistant-frontend/commit/2c86b12e7ceb5c9421e5d0907a2b24c0176a24ba))
- Let the owner choose when a shared account plays for others (#3343) ([f1a86a3](https://github.com/jrhubott/music-assistant-frontend/commit/f1a86a3fb2e630e83585670170252030c87ecaa4))

## 2.11.0.dev202611261512

Built 2026-11-26 15:37 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/e7715ffb742033bb058895101ab31a0087ce6ad7) (e7715ffb7)

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/b60d2a738784...e7715ffb7420))

- Keep PR automation working without `pull_request_target` (#3344) ([a4f9709](https://github.com/jrhubott/music-assistant-frontend/commit/a4f970909bb8aa11075b2120979dc8cee719a735))

## 2.11.0.dev202611252232

Built 2026-11-25 22:57 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b60d2a7387848f4b4003242028c4d2c5500f8701) (b60d2a738)

### Server: no new commits

### Frontend: 8 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/4a20a356a808...b60d2a738784))

- Lokalise translations update (#3312) ([14c6d47](https://github.com/jrhubott/music-assistant-frontend/commit/14c6d472d1ed9924b3fd0e75b1642c8d4e54f504))
- Don't list recent searches when you search for pages (#3332) ([8ced67a](https://github.com/jrhubott/music-assistant-frontend/commit/8ced67abb3d23a97caa11bef8720a9c84b0a3396))
- Don't search in the background when you switch to Pages (#3330) ([56f0126](https://github.com/jrhubott/music-assistant-frontend/commit/56f01266f5358bf4e7b9836fcd070d94d9d6a37f))
- Fix a live sources search test that failed at random (#3331) ([8ba3968](https://github.com/jrhubott/music-assistant-frontend/commit/8ba396844c015d9d20e84e7100ed32068b889afb))
- Stop searching in the background after you leave a search (#3329) ([f65e102](https://github.com/jrhubott/music-assistant-frontend/commit/f65e1025c10208ba3fa6a209e746fafe564a7b69))
- Don't repeat the previous search when you change a search filter (#3309) ([87581db](https://github.com/jrhubott/music-assistant-frontend/commit/87581db34110ff137f32c7b5af84bc5f34f38445))
- Leave the player out of the Live sources header (#3328) ([4601098](https://github.com/jrhubott/music-assistant-frontend/commit/460109859ad317bb88d99aa5129d083fd2b46e99))
- Show the update of a community provider that does not run (#3327) ([6cef00d](https://github.com/jrhubott/music-assistant-frontend/commit/6cef00d5ff522002765d2e2e51f84970519f23c5))

## 2.11.0.dev202611241741

Built 2026-11-24 18:02 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4a20a356a808c9f174e261e8b8dcc7416d2ccc77) (4a20a356a)

### Server: no new commits

### Frontend: 16 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/2c0b749358e6...4a20a356a808))

- Bump eslint-plugin-vue from 10.11.1 to 10.12.1 (#3321) ([074579c](https://github.com/jrhubott/music-assistant-frontend/commit/074579c4d43bba3954e9a4b41a221cf582966a00))
- Bump vue-i18n from 11.4.18 to 11.4.23 (#3325) ([90d1278](https://github.com/jrhubott/music-assistant-frontend/commit/90d1278ccd80164ac879bcbdb0b165b1dfbb8d4a))
- Bump vue from 3.5.45 to 3.5.46 (#3318) ([3e83c76](https://github.com/jrhubott/music-assistant-frontend/commit/3e83c76d67f26482f6d0d87e99049888fb2fdb26))
- Bump marked from 18.2.0 to 18.2.1 (#3319) ([3fa6512](https://github.com/jrhubott/music-assistant-frontend/commit/3fa6512b7363a54a95f5421dca00ccf571b972ac))
- Bump tailwindcss from 4.3.3 to 4.3.5 (#3320) ([c0626ba](https://github.com/jrhubott/music-assistant-frontend/commit/c0626ba59b3d77a24675109420c7aa5f3fccdeac))
- Bump tailwind-merge from 3.7.0 to 3.7.1 (#3323) ([97bdb06](https://github.com/jrhubott/music-assistant-frontend/commit/97bdb069665180f142a6b09caa090e42429f52a1))
- Bump vite-plugin-webfont-dl from 3.13.1 to 3.14.1 (#3324) ([52e166f](https://github.com/jrhubott/music-assistant-frontend/commit/52e166fc69cf0ecf873d25c5678c6f720b96ee92))
- Bump typescript-eslint from 8.72.1 to 8.73.0 (#3316) ([17b45c0](https://github.com/jrhubott/music-assistant-frontend/commit/17b45c032241091b6286cdc12d4260fa592ad742))
- Bump eslint from 10.14.0 to 10.15.0 (#3322) ([da0f8be](https://github.com/jrhubott/music-assistant-frontend/commit/da0f8be834c26eb67797f4e16e2aaa8b85460391))
- Bump lint-staged from 17.6.0 to 17.6.1 (#3317) ([2338303](https://github.com/jrhubott/music-assistant-frontend/commit/2338303a9140d7e898db063ec77fd4d03d62a1d9))
- Bump actions/create-github-app-token from 3.3.0 to 3.4.0 (#3315) ([b278d1a](https://github.com/jrhubott/music-assistant-frontend/commit/b278d1a133e0a44365080e28c284655dc968d1ef))
- Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (#3314) ([f4e9cd6](https://github.com/jrhubott/music-assistant-frontend/commit/f4e9cd6d095fa4b237f1c83066e4ea8c6f3fbe4d))
- Bump actions/dependency-review-action from 5.0.0 to 5.0.1 (#3313) ([de8d35f](https://github.com/jrhubott/music-assistant-frontend/commit/de8d35f164bfa3795eb3e543e80820529fb7994c))
- Make the play button's loading ring smoother (#3310) ([2e999bf](https://github.com/jrhubott/music-assistant-frontend/commit/2e999bfe569ffd75e0ebba7bc71e6e93a6c4356d))
- Search listings when you pause typing instead of on every letter (#3307) ([89c7e1d](https://github.com/jrhubott/music-assistant-frontend/commit/89c7e1d9721bbc1ecfe7c306dd4a1bb00e1af59a))
- Simplify the seed search in the smart playlist editor (#3306) ([ff00e62](https://github.com/jrhubott/music-assistant-frontend/commit/ff00e62fc50e6be518bb430d997641c181521aa7))

## 2.11.0.dev202611232121

Built 2026-11-23 21:39 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2c0b749358e6a399100264ff64f3944a2e085a7e) (2c0b74935)

### Server: no new commits

### Frontend: 8 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/4abc0427d8c1...2c0b749358e6))

- Show where a live source comes from when it has no player (#3301) ([1514734](https://github.com/jrhubott/music-assistant-frontend/commit/1514734b4c4517a63a195088b63789af16692f3a))
- Move the player buttons to the newer button style (#3304) ([3b628cd](https://github.com/jrhubott/music-assistant-frontend/commit/3b628cd8c81b5482d9c3f23b9c9a280dd96cebee))
- Open library audiobooks and podcast episodes from the fullscreen player (#3300) ([9ea51f7](https://github.com/jrhubott/music-assistant-frontend/commit/9ea51f71dd13f2852980522fdfe58288f79666b2))
- Remove unused Music Quiz texts (#3308) ([6619e80](https://github.com/jrhubott/music-assistant-frontend/commit/6619e807fe6d99d50558b25e1f9cc1aa4c82c0d2))
- Show an add to playlist button instead of the heart for podcast episodes (#3303) ([54b36df](https://github.com/jrhubott/music-assistant-frontend/commit/54b36dfe85b8f8706bf22aadae59eba22612f277))
- Fix misleading search text in Music Quiz (#3305) ([02c477a](https://github.com/jrhubott/music-assistant-frontend/commit/02c477a9855f8a797f924bcd978d4577d58cfff1))
- Show the chapter as title in the minimized player (#3299) ([3c2d8f6](https://github.com/jrhubott/music-assistant-frontend/commit/3c2d8f6d9892ade44662094ea39feeb371f2056a))
- Search only when you press Enter in party, quiz and smart playlist search (#3302) ([dc5ef9a](https://github.com/jrhubott/music-assistant-frontend/commit/dc5ef9a90f924c1effd314f1a6a9f4ca15ae4049))

## 2.11.0.dev202611231304

Built 2026-11-23 13:29 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/1db37d4e22e700b5651a390d66a185aa3fb13871) (1db37d4e2)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4abc0427d8c16d207c2310c23e9057f742f362dc) (4abc0427d)

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/987b9ad962c3...1db37d4e22e7))

- Party: expand PIN host controls ([877a04b](https://github.com/jrhubott/music-assistant-server/commit/877a04b8aa4e8b109386ef891b87b3fc2e67555e))

### Frontend: 2 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/49af3f6db092...4abc0427d8c1))

- Party: add full host controls to the guest page ([3919648](https://github.com/jrhubott/music-assistant-frontend/commit/3919648c4c0e9e01d773a335b268a4dc134a6697))
- Party screen: move Top DJs with the anti burn-in swap ([72e3a31](https://github.com/jrhubott/music-assistant-frontend/commit/72e3a31789747915a638e12e73a8204eab2102e7))

## 2.11.0.dev202611221936

Built 2026-11-22 20:02 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/987b9ad962c34145b992862f74fb8937a4940c57) (987b9ad96)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/49af3f6db092ad57912daff94548b3c858e636ca) (49af3f6db)

### Server: 5 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/a6e6df46d5c7...987b9ad962c3))

- Standardise the naming across the BBC Sounds provider code (#8006) ([2297db5](https://github.com/jrhubott/music-assistant-server/commit/2297db51b86bcd532a376eaa7049961abe1d7764))
- Use library method for removing cookie jar when unloading BBC Sounds (#8044) ([49b124b](https://github.com/jrhubott/music-assistant-server/commit/49b124b944c8133e673996af628fbf6913f267dc))
- Deezer: fix audiobooks stopping after the first chapter (#8054) ([cb056ca](https://github.com/jrhubott/music-assistant-server/commit/cb056ca32ec8f49867d657a760381eb61823d84d))
- Show how far the server's clock runs off in the diagnostics report (#8051) ([bfd87a5](https://github.com/jrhubott/music-assistant-server/commit/bfd87a5a1ce97df101e806febfa61f916e55b40f))
- Show a WiiM stereo pair as one player (#7988) ([057a0f1](https://github.com/jrhubott/music-assistant-server/commit/057a0f172580f4dddea16ae8905b2eef0a659914))

### Frontend: 4 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/9ca880e45b5c...49af3f6db092))

- Find live sources by name in search (#3297) ([b4854be](https://github.com/jrhubott/music-assistant-frontend/commit/b4854be473ffb2b92da80ecda3dbb6bb7626db2c))
- Add a Live sources page (#3295) ([c39b369](https://github.com/jrhubott/music-assistant-frontend/commit/c39b3695c185995408c5efc38f3984411ce5a251))
- Show the Live sources folder by name in Browse (#3294) ([ba9426e](https://github.com/jrhubott/music-assistant-frontend/commit/ba9426e0f6cb9c091aa6be3e95f1a0d8eb226b7b))
- Add a subwoofer to Sendspin multi-channel players (#3286) ([10bb300](https://github.com/jrhubott/music-assistant-frontend/commit/10bb30073fe3096a5af343ae8d0ae640e9eb7273))

## 2.11.0.dev202611220511

Built 2026-11-22 05:31 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/a6e6df46d5c79a32a3b06b81b23650557c89eab3) (a6e6df46d)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/9ca880e45b5cb1c52f6443c903823daf9465f71e) (9ca880e45)

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/a575610980d1...a6e6df46d5c7))

- Tie Hue Party Auto brightness to the song's energy ([7a2a9f9](https://github.com/jrhubott/music-assistant-server/commit/7a2a9f9678aeb06c54baea6434609f0b287c96d5))

### Frontend: no new commits

## 2.11.0.dev202611220424

Built 2026-11-22 04:43 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/a575610980d17ca9e512ba4e7d83b281f573507e) (a57561098)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/9ca880e45b5cb1c52f6443c903823daf9465f71e) (9ca880e45)

### Server: 20 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/fa6ecc8e429a...a575610980d1))

- Catch drops after a rising build in Hue Party Auto ([7906304](https://github.com/jrhubott/music-assistant-server/commit/7906304e0c00dfe6db63753b8ab82a58f6b8a36f))
- Add dance floor and party modes to Hue Lights Sync ([a237a6a](https://github.com/jrhubott/music-assistant-server/commit/a237a6a269934d589508c3bd93d1e3bb9529fddd))
- ⬆️ Update music-assistant-frontend to 2.17.378 (#8052) ([3cc661d](https://github.com/jrhubott/music-assistant-server/commit/3cc661d46429ca62a1f505507ddfb7a89e62bae1))
- Stop showing Spotify Connect playback on a speaker that is off (#8047) ([b1f9602](https://github.com/jrhubott/music-assistant-server/commit/b1f9602c1e74283888c0ec38bc35cf2e029ca972))
- Keep AirPlay and Sendspin groups in sync when the server's clock runs fast or slow (#8040) ([5da3671](https://github.com/jrhubott/music-assistant-server/commit/5da36710ce66b500d6c7c187ec092b1d89066eda))
- Show an error when no speaker of a universal group can play (#8048) ([fd20a75](https://github.com/jrhubott/music-assistant-server/commit/fd20a7596d227e78ce9cad8ef4298353f773ada2))
- Stop Sonos speakers going silent when a track repeats (#8038) ([f539f97](https://github.com/jrhubott/music-assistant-server/commit/f539f97c39a8c51f869e38e2c4a55b5fabcbf285))
- Add Spotify Recently Played browse folder and recommendation row (#8024) ([38e70db](https://github.com/jrhubott/music-assistant-server/commit/38e70dbd06d143d4ea7beb97390734e7d7602a4e))
- Send fewer Spotify search requests (#8030) ([95975c7](https://github.com/jrhubott/music-assistant-server/commit/95975c7080c12c9cd62535834d143b131b0af631))
- Stop an announcement to an AirPlay group from resuming the old queue (#7959) ([a3acc37](https://github.com/jrhubott/music-assistant-server/commit/a3acc375bc706323ac8fc4dafe14650373ed0914))
- Share the 'can this speaker play now' check between plugins (#8045) ([23bf06a](https://github.com/jrhubott/music-assistant-server/commit/23bf06ace147b230f68468b00db0a226d8787f16))
- Let speakers switch back to the AirPlay Receiver and play it once they are on (#8028) ([ee58111](https://github.com/jrhubott/music-assistant-server/commit/ee5811120671909432cea2af69c176c81c43348b))
- Show how long to wait when a provider is rate limited (#8025) ([91aa9dc](https://github.com/jrhubott/music-assistant-server/commit/91aa9dcb038222d9043eec8c54c46024249a54f9))
- Control each zone of a Sonos Amp Multi separately (#8032) ([4bb0e13](https://github.com/jrhubott/music-assistant-server/commit/4bb0e13ba3e59320674cfec1023ce7091feafb0b))
- Add or remove a subwoofer on combined Sendspin speakers (#8000) ([81ad03c](https://github.com/jrhubott/music-assistant-server/commit/81ad03c39fd2d0d95c28b845b75b9775f02a25aa))
- Add a subwoofer to combined Sendspin speakers (#7999) ([cdcc454](https://github.com/jrhubott/music-assistant-server/commit/cdcc454bead33dec851063957e21eccdeff99cbd))
- Fix Apple HomeView speakers staying silent on AirPlay 2 (airplay-cli v0.5.16) (#8042) ([f967754](https://github.com/jrhubott/music-assistant-server/commit/f967754284cbb38b85d74b517052df04ae5bd385))
- Speed up two slow AirPlay tests (#8041) ([4422531](https://github.com/jrhubott/music-assistant-server/commit/44225317b411a2495b07710f3888c61bd6d930b6))
- Bring an AirPlay speaker in a Sendspin group back within seconds after it drops out (#8034) ([6310991](https://github.com/jrhubott/music-assistant-server/commit/6310991be0040579e2768940bc6e41031d54db08))
- Gather live sources in one Browse folder, and list them for the app (#8037) ([e8363ab](https://github.com/jrhubott/music-assistant-server/commit/e8363ab853559b810aae966a32994456171769dc))

### Frontend: no new commits

## 2.11.0.dev202611220012

Built 2026-11-22 00:38 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/fa6ecc8e429a6001ced0d463c3f73611a9c5921f) (fa6ecc8e4)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/9ca880e45b5cb1c52f6443c903823daf9465f71e) (9ca880e45)

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/1730114b9b62...9ca880e45b5c))

- Move party tips to a full-width bar and hide fullscreen buttons with anti burn-in ([8b33ee1](https://github.com/jrhubott/music-assistant-frontend/commit/8b33ee1850e2047d6525766e75e7fff1f20780fe))

## 2.11.0.dev202611212031

Built 2026-11-21 20:50 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/fa6ecc8e429a6001ced0d463c3f73611a9c5921f) (fa6ecc8e4)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/1730114b9b62ac20c1b3caaf791a292ba11147c9) (1730114b9)

### Server: 4 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/682965c58d1a...fa6ecc8e429a))

- Party: add fair queue, PIN host controls and a lyrics-only setting ([6cd4a1a](https://github.com/jrhubott/music-assistant-server/commit/6cd4a1a89cd99c1d2469bf0be5126a4ff43d03a4))
- Party: describe the burn-in swap between songs ([e95d623](https://github.com/jrhubott/music-assistant-server/commit/e95d623bce759ccbe3251205c74ee8abe9f7a02d))
- Party: add a setting to hide the copy link button ([bd6182a](https://github.com/jrhubott/music-assistant-server/commit/bd6182a77e5dddd4b1b2c159c1021210727d18c9))
- Party: add a setting for word-by-word lyrics ([5e7afba](https://github.com/jrhubott/music-assistant-server/commit/5e7afbabac66fceebd97f4c73e26079a8291dbe6))

### Frontend: 6 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/df7bb55f801e...1730114b9b62))

- Party: add host mode and lyrics-only messages to the guest page ([4014359](https://github.com/jrhubott/music-assistant-frontend/commit/4014359d234a48a02422f0ce6ba1444c26fe1411))
- Party screen: only swap sides for burn-in between songs ([08f3792](https://github.com/jrhubott/music-assistant-frontend/commit/08f37924262b3862506288b811efdb3d09059ad3))
- Party screen: remove the Powered by Music Assistant footer ([5747353](https://github.com/jrhubott/music-assistant-frontend/commit/57473534450f55d054e1befdb9ceaf28eb07b056))
- Party tips: match the song badges and add four tips ([fa621c1](https://github.com/jrhubott/music-assistant-frontend/commit/fa621c119bb7840e438655739a538c44a477ee24))
- Party: add a setting to hide the copy link button ([c02b5cd](https://github.com/jrhubott/music-assistant-frontend/commit/c02b5cd80f1fba6619d0231c53a243399e49cd4b))
- Party dashboard: add a setting for word-by-word lyrics ([0ec773a](https://github.com/jrhubott/music-assistant-frontend/commit/0ec773af0e3172bfae63f8d5f80c6dcc255af405))

## 2.11.0.dev202611211653

Built 2026-11-21 17:18 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/682965c58d1a5d45a6c1e2eaa7ef193d53867b7f) (682965c58)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/df7bb55f801e4ee235109aa0a3d872e6377aee02) (df7bb55f8)

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/6e02d3c152f8...682965c58d1a))

- Add a Wake AirPlay button for Sonos speakers that stopped announcing it ([d1f4f30](https://github.com/jrhubott/music-assistant-server/commit/d1f4f3050222b6632435f58deeb6af485a97c00a))

### Frontend: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/97112d821b57...df7bb55f801e))

- Replace dynamic sample and dashboard icons with Lucide (#3292) ([565b515](https://github.com/jrhubott/music-assistant-frontend/commit/565b515dcbe69c56f6b8b4644c63602dd5b890b2))
- Replace settings icons with Lucide (#3293) ([22b9ba8](https://github.com/jrhubott/music-assistant-frontend/commit/22b9ba885e64c45a6b4ff80ec048a71e62e46bdd))
- Show a live source once in now playing (#3291) ([40478bd](https://github.com/jrhubott/music-assistant-frontend/commit/40478bd054c121fe1af8093c347b4c254a59e3bb))

## 2.11.0.dev202611211629

Built 2026-11-21 16:53 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/6e02d3c152f84102a4ef6dd89a599b564f1ebc88) (6e02d3c15)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/97112d821b57b3ca93ea37e5c587e49fc781470e) (97112d821)

### Server: 9 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/82a0912b5c23...6e02d3c152f8))

- Give the follow handler tests' stub provider the sources a config update reads ([fa28b85](https://github.com/jrhubott/music-assistant-server/commit/fa28b85a5806962215d0ac74dbc04d7a27ecc47f))
- Respect a rate limit from Zvuk Music and KION Music (#8036) ([ab5531a](https://github.com/jrhubott/music-assistant-server/commit/ab5531a84f10718e641daa0b00580c025fbbd369))
- Keep the sleep timer when pausing a player that can't pause (#8033) ([5013cf4](https://github.com/jrhubott/music-assistant-server/commit/5013cf4b8bc13d8f69a41c6a88a415a7cd19e0e0))
- Deezer: give audiobook authors their own pages (#7927) ([8d13a78](https://github.com/jrhubott/music-assistant-server/commit/8d13a7862a4ecccb5add617cbad1a2ca230e5999))
- Speakers say which of their sources are inputs (#8029) ([9ad9972](https://github.com/jrhubott/music-assistant-server/commit/9ad9972ca6f34015a8f38377d2fc6d58fcf38371))
- Fail playlist-migration matching per track instead of per provider (#7881) ([b628d60](https://github.com/jrhubott/music-assistant-server/commit/b628d60e581a472f9021a7d63c6eaf3312aff153))
- Share one method for storing the main artists of albums and tracks (#7998) ([ff104e2](https://github.com/jrhubott/music-assistant-server/commit/ff104e29cef196137a156cb139d0343c48273290))
- Speed up library pages and the MusicBrainz link run on a new install (#7984) ([192df99](https://github.com/jrhubott/music-assistant-server/commit/192df99bb80091287d67204ba87a8020f84b8d43))
- Show a live source by its own name on its own player (#8031) ([b6a755a](https://github.com/jrhubott/music-assistant-server/commit/b6a755a909825fb8083c99951e8966e161fa4f86))

### Frontend: 0 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e5acd4f37223...97112d821b57))


## 2.11.0.dev202611211502

Built 2026-11-21 15:28 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/82a0912b5c23d212a4567c2c5a6acd98fa239395) (82a0912b5)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/e5acd4f37223f0a23989f21fb447cc9ff37a803d) (e5acd4f37)

### Server: 8 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/419af4e0e13a...82a0912b5c23))

- Remove an old upgrade step that switched disabled players back on (#7981) ([1c6ad96](https://github.com/jrhubott/music-assistant-server/commit/1c6ad964b7a472f050ae3eab649025414310ab12))
- Check broad error catches in playback and the player providers (#7979) ([15d6bf1](https://github.com/jrhubott/music-assistant-server/commit/15d6bf17503464e06ae4ba711c1bf467a326d5d3))
- Remove duplicate albums found during the MusicBrainz lookup (#7821) ([4fb2cae](https://github.com/jrhubott/music-assistant-server/commit/4fb2cae894f6abebfbc8ff0f6c7120ff9d6a6ac9))
- Line-in sources follow the player access of the user (#8015) ([9b5ff42](https://github.com/jrhubott/music-assistant-server/commit/9b5ff42f4ab0ffa5b8e8fc1dd4f32d93443fc1db))
- Don't abort a playlist migration or import when a music service rate limits (#8026) ([bfb1fc3](https://github.com/jrhubott/music-assistant-server/commit/bfb1fc328e93bffdf27ccd62e87aa4e76940d3b6))
- Use public provider properties and helpers in the Apple Music provider (#8022) ([5fe7a96](https://github.com/jrhubott/music-assistant-server/commit/5fe7a96f238fda0172b4f9d06488669ca292973a))
- Update to latest py-opensonic (#8020) ([e96268a](https://github.com/jrhubott/music-assistant-server/commit/e96268a8fea79be44e7f1fc3f278772d824e0d6e))
- ⬆️ Update music-assistant-models to 1.1.249 (#8027) ([201f645](https://github.com/jrhubott/music-assistant-server/commit/201f64537d93c412d12825e0a227f432cbbf67c8))

### Frontend: 4 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/b2cf99a6368c...e5acd4f37223))

- Show only lights that really follow a speaker as followers ([9487d66](https://github.com/jrhubott/music-assistant-frontend/commit/9487d66d847120d5a3bf3d20f844737cf100c94e))
- Show each analysis module's progress on its own card (#3289) ([26a9180](https://github.com/jrhubott/music-assistant-frontend/commit/26a9180c5eb5e4cec18e39d03082833f65e2efab))
- Open settings in place on Metadata, Audio analysis and Background tasks (#3288) ([a001d7b](https://github.com/jrhubott/music-assistant-frontend/commit/a001d7be24942d8778835d600d1b86f75a7626c2))
- Show a missing AI engine under its picker (#3287) ([88b7bcc](https://github.com/jrhubott/music-assistant-frontend/commit/88b7bcc5c0b9fb1f8eb966b4c09d2ca63b0b28ef))

## 2.11.0.dev202611210750

Built 2026-11-21 08:12 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/419af4e0e13aa79b22e0afc967892298f4a26619) (419af4e0e)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b2cf99a6368cf45d4e95d186014eaf9a6493b4b0) (b2cf99a63)

### Server: 42 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/ae59f69dd7c9...419af4e0e13a))

- Let lights follow a multi-channel speaker on its own protocol ([86280b5](https://github.com/jrhubott/music-assistant-server/commit/86280b5df5fc996b63da9fca8823886dd3fdfd5c))
- Move the light follow scenario to the top of Grouping as GROUP-900 ([a717e98](https://github.com/jrhubott/music-assistant-server/commit/a717e98e9d7b56c4d7244d3b2353c6f8649d3e2c))
- Restart playback when a speaker drops its stream and goes silent (#8017) ([772e48c](https://github.com/jrhubott/music-assistant-server/commit/772e48cc70c6ac501f767ce85d89b1cb6960f352))
- Stop an AirPlay device from taking the model of another device with the same name (#7978) ([7bed10f](https://github.com/jrhubott/music-assistant-server/commit/7bed10fab99ddd741478a151832baf667ac4f727))
- Tidy up after the queue took over releasing audio (#8013) ([26682cc](https://github.com/jrhubott/music-assistant-server/commit/26682cc181edb4844990fb0c5a7434efbb761632))
- Don't quit Cast sessions that Music Assistant didn't start (#7811) ([048d03f](https://github.com/jrhubott/music-assistant-server/commit/048d03f978b37d99b4ab315bb1be7cc272197d68))
- Bring a squeezelite player back to the power state it had (#8005) ([9ad09ae](https://github.com/jrhubott/music-assistant-server/commit/9ad09aee8b35b93fccd0eaab9ce22a22c5afe618))
- ⬆️ Update music-assistant-frontend to 2.17.377 (#8016) ([9996e94](https://github.com/jrhubott/music-assistant-server/commit/9996e9414b76ae9db59c76adda266d411108b15e))
- Name the audio input of a Sendspin player (#8010) ([0a06967](https://github.com/jrhubott/music-assistant-server/commit/0a069672482b67a13eb878903dbe61adeee0f8da))
- Keep a track playing when a radio queue refreshes its upcoming tracks (#7894) ([86d6e50](https://github.com/jrhubott/music-assistant-server/commit/86d6e50d34dd90cb4fd951e54c9a1e15ed0aa268))
- Use MP3 by default for most Google Cast speakers to prevent dropouts (#8011) ([0d4edc8](https://github.com/jrhubott/music-assistant-server/commit/0d4edc840dfafc7305844bef305020709130ccf3))
- Let the queue alone decide when the audio of a track is released (#7884) ([55a42e7](https://github.com/jrhubott/music-assistant-server/commit/55a42e7dc1d85913a8e16a2fff3c98fde0efdeea))
- Show only the pre-announce toggle in basic announcement settings (#8009) ([3b5699a](https://github.com/jrhubott/music-assistant-server/commit/3b5699a23073ca692d42893a9002b063c633eff3))
- Keep Sonos playing after the upcoming tracks are replaced (#8004) ([dcd891f](https://github.com/jrhubott/music-assistant-server/commit/dcd891feb4f573f5d13d919025189d9b7e98e84e))
- Show the background task limit without the advanced switch (#8008) ([e1e79c4](https://github.com/jrhubott/music-assistant-server/commit/e1e79c48c408d5a97d2d20990724e0414b0b99d8))
- Emby provider: support audiobook libraries (#7962) ([85136fc](https://github.com/jrhubott/music-assistant-server/commit/85136fcbd630036f1e2231507236e52516a707b0))
- Bump transformers to 5.23.0 and huggingface-hub to 2.4.0 (#8002) ([7cda51b](https://github.com/jrhubott/music-assistant-server/commit/7cda51b69921501593e02f1c3496bcaa599d21e9))
- Support native decoding Jellyfin wma formats, including wmapro & wmalossless (#7989) ([fa41378](https://github.com/jrhubott/music-assistant-server/commit/fa41378e1e14ddf817fb11ab4a26ca99c9ac55e1))
- Narrow broad exception handlers in Plex and Plex Connect (BLE001) (#7992) ([8d7a77f](https://github.com/jrhubott/music-assistant-server/commit/8d7a77faaafd9d87de205bcc20627b963d642c4e))
- Make the Audio Analysis settings page read less from disk on large libraries (#7991) ([166bcd5](https://github.com/jrhubott/music-assistant-server/commit/166bcd56422d763e807637226a746fff05672ee0))
- Call the player queue defaults Playback in setting texts (#7990) ([8a5dae9](https://github.com/jrhubott/music-assistant-server/commit/8a5dae9c495690d5e451f027cbe0efb6d81f03bd))
- Close the first-time setup 15 minutes after the server starts (#7410) ([86eab1f](https://github.com/jrhubott/music-assistant-server/commit/86eab1ff5eb53310d17bc2ecba9771ca10f435d0))
- Describe how a player provider delivers a set of speakers (#7983) ([d09d26e](https://github.com/jrhubott/music-assistant-server/commit/d09d26ef3a3492695d39bae50b31101eb12d0a14))
- Follow Home app volume changes on an idle HomePod (#7982) ([0c85ff8](https://github.com/jrhubott/music-assistant-server/commit/0c85ff8849b56d1fe05500d55fad6c1ac3e21a73))
- Keep an Apple TV room audible after switching its audio output (#7977) ([38ca99c](https://github.com/jrhubott/music-assistant-server/commit/38ca99c76e1c105fc38317bcad01ae9ab872368c))
- Play a stereo pair of HomePods as one player (#7937) ([515d036](https://github.com/jrhubott/music-assistant-server/commit/515d036053a19adb0acd29009c4666dedfdbe4ca))
- ⬆️ Update music-assistant-frontend to 2.17.376 (#7985) ([9b0ab9b](https://github.com/jrhubott/music-assistant-server/commit/9b0ab9b6264daebd71525161fc7bd96971575271))
- Play an Apple TV and its HomePods in a Sendspin group (#7950) ([74fbc26](https://github.com/jrhubott/music-assistant-server/commit/74fbc2605b483772d9458b6e5f1d25e8811d3ca7))
- Match album tracks to MusicBrainz by release length and ISRC (#7845) ([05a69a6](https://github.com/jrhubott/music-assistant-server/commit/05a69a60c4d4049a6ac52b71efdb4fcb2ba4e238))
- Apply Home Assistant player control changes right away (#7975) ([8ae3a4f](https://github.com/jrhubott/music-assistant-server/commit/8ae3a4fe52a1db8d8121ace472d301002aaf7c0e))
- Map OpenSubsonic release_types field onto MusicAssistant AlbumType. (#7951) ([a886664](https://github.com/jrhubott/music-assistant-server/commit/a8866645f038f84ee1aef6749001c080c2deb00a))
- List Home Assistant as an AI and text-to-speech service (#7974) ([4110870](https://github.com/jrhubott/music-assistant-server/commit/4110870d45e3bb8f6a3ba2a6135336f4176b8d7c))
- Keep Sonos playing when crossfading into a track added after playback started (#7964) ([8d1d6c2](https://github.com/jrhubott/music-assistant-server/commit/8d1d6c27710438158257b866b41f84d27ff7e7ca))
- Shorter Spotify Soloist setup texts (#7973) ([e7673f1](https://github.com/jrhubott/music-assistant-server/commit/e7673f1507af52f9b62ea77a4df442af737f0c47))
- Reuse your Soloist API key between Spotify and Spotify Connect (#7972) ([28fce35](https://github.com/jrhubott/music-assistant-server/commit/28fce359e96213164b4323b8aa2ec983d06aec83))
- Keep open sessions up to date after a profile or preference change (#7971) ([501408b](https://github.com/jrhubott/music-assistant-server/commit/501408b1daa896d93554b782a76d22ab3d5e6d2c))
- Log ISRCs that MusicBrainz lacks for an album (#7831) ([c6c67dd](https://github.com/jrhubott/music-assistant-server/commit/c6c67dda21dd49946640c808aa994e78a3bd8c10))
- Fix an occasionally failing mDNS lookup test (#7969) ([f6dbcd7](https://github.com/jrhubott/music-assistant-server/commit/f6dbcd7ec5095533ea3708b39a0a32e5cd70f11e))
- Fix Sendspin failing to start when port 8927 is taken (#7792) ([091b6b2](https://github.com/jrhubott/music-assistant-server/commit/091b6b2c1a3a5625f93c2072bc2c5792ca2c0900))
- Play an Apple TV and its HomePods as one player (#7936) ([667d645](https://github.com/jrhubott/music-assistant-server/commit/667d645ddbd8f6580cfd277ae954e78942a94b11))
- …and more, see the compare link

### Frontend: no new commits

## 2.11.0.dev202611202015

Built 2026-11-20 20:36 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/ae59f69dd7c981456270ee099e2d19780657ec78) (ae59f69dd)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/b2cf99a6368cf45d4e95d186014eaf9a6493b4b0) (b2cf99a63)

### Server: no new commits

### Frontend: 36 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/2f8877c55569...b2cf99a6368c))

- Add share links for tracks, albums and artists (#3040) ([fa83313](https://github.com/jrhubott/music-assistant-frontend/commit/fa83313c6f7454b094c7652ebfe70e3ef5f4493a))
- Open the docs at the new Playback heading from a player's Playback page (#3285) ([0ca85ee](https://github.com/jrhubott/music-assistant-frontend/commit/0ca85eec89fe71cabd65333823330f45ce60f2c3))
- Return to the previous page after saving settings (#3284) ([879e683](https://github.com/jrhubott/music-assistant-frontend/commit/879e6837ba6428e563c3c7019cd0daf300da1ae8))
- Add a back arrow to Settings pages (#3282) ([6b69177](https://github.com/jrhubott/music-assistant-frontend/commit/6b69177afa62fc6f5bf4488ec00b6a8db4b73ad0))
- Keep Escape going back after picking from a dropdown (#3283) ([6b14f59](https://github.com/jrhubott/music-assistant-frontend/commit/6b14f5920ae3339786471e703336ffb791e42d92))
- Call each player's queue settings Playback (#3281) ([5555b9b](https://github.com/jrhubott/music-assistant-frontend/commit/5555b9b53bcdf42ca3feb4a73f8044a6b1fb24f5))
- Redesign the setup wizard layout (#3280) ([b00f1e5](https://github.com/jrhubott/music-assistant-frontend/commit/b00f1e5751935cf214125dfa961d1905c0c31a2f))
- Show the AI step's services without a settings link (#3279) ([b99e0c7](https://github.com/jrhubott/music-assistant-frontend/commit/b99e0c770feb4c594cd17cce8af9c36f5b639887))
- Show Audio analysis and Metadata on one page each (#3274) ([290bbf5](https://github.com/jrhubott/music-assistant-frontend/commit/290bbf5de8c1d7de068beb27cc8db5c6d04138f6))
- Do the Home Assistant settings right on its page (#3275) ([a628180](https://github.com/jrhubott/music-assistant-frontend/commit/a628180de5f3df8988e05c1cd055439f5ea58f85))
- Save settings that apply right away without a Save button (#3276) ([ad8d6c8](https://github.com/jrhubott/music-assistant-frontend/commit/ad8d6c8e6e43c4424db4be00829a140f34ebad02))
- Pick the engine of each AI feature right on the AI page (#3273) ([e37e18b](https://github.com/jrhubott/music-assistant-frontend/commit/e37e18b5d0794a93fef79444d73d7713a525e9f0))
- Make the remaining setup wizard steps more inviting (#3270) ([6c7c1d1](https://github.com/jrhubott/music-assistant-frontend/commit/6c7c1d1bdeb3d49acc45d4d84a70943ef9257972))
- Keep Settings in a centred column on wide screens (#3272) ([a98df33](https://github.com/jrhubott/music-assistant-frontend/commit/a98df3330b7dbcd1adba512344dbedbeebb81352))
- Add AI services right on the AI page (#3271) ([f8db007](https://github.com/jrhubott/music-assistant-frontend/commit/f8db007b1c75a4462c568f6a211f0696cf7405e5))
- Polish the setup wizard's choice and music app steps (#3265) ([055cb47](https://github.com/jrhubott/music-assistant-frontend/commit/055cb479e836cf240d7e17953cac83faebd711f5))
- Make choosing a folder for Local files simpler (#3269) ([d454012](https://github.com/jrhubott/music-assistant-frontend/commit/d4540121d91549145fc06f90685442d92d4d7c17))
- Add a folder or network share right from the folder picker (#3267) ([51e4910](https://github.com/jrhubott/music-assistant-frontend/commit/51e491012e44b12cc35372e62c06219f90e359aa))
- Line up the category labels on provider cards (#3268) ([05e2ac4](https://github.com/jrhubott/music-assistant-frontend/commit/05e2ac4870fd3bd207f3be44938cf69b0e1eea13))
- Make the optional steps of the setup wizard more inviting (#3266) ([37f7c5f](https://github.com/jrhubott/music-assistant-frontend/commit/37f7c5f56ca39baece61300a3ceb5039021fac15))
- Reorder and hide the rows of a podcast episode page (#3246) ([46cf150](https://github.com/jrhubott/music-assistant-frontend/commit/46cf150c21ec7bc42dbaee6e8a6c8d6330d2f4d9))
- Start the first setup with a welcome and keep account creation in the wizard (#3264) ([628a922](https://github.com/jrhubott/music-assistant-frontend/commit/628a9225ef8aaf42fac5cad8643b282e99f14524))
- Explain how to set up a fresh server when using the dev frontend (#3263) ([bee28f2](https://github.com/jrhubott/music-assistant-frontend/commit/bee28f22119a4ef50f6bbdf2c6a2371c164e2e21))
- Clarify library-based statistics (#3132) ([12a202b](https://github.com/jrhubott/music-assistant-frontend/commit/12a202b6b01281eccdf7402dcc900d87f833ee90))
- Offer enabled guests in selected music-source sharing (#3219) ([ff4c9c4](https://github.com/jrhubott/music-assistant-frontend/commit/ff4c9c46f06cf45563d0b4331ed662dc61c4874d))
- Open a Discover section in full by clicking its title (#3114) ([2a01093](https://github.com/jrhubott/music-assistant-frontend/commit/2a010937c7a5e12f4a1e8c9a34e9a4c1ab494dcf))
- Ask about AI in the setup wizard (#3262) ([b95dee8](https://github.com/jrhubott/music-assistant-frontend/commit/b95dee8972197a554e939bb1794e678e9b7e1611))
- Open the Marketplace on AI services from the AI page (#3261) ([d15a5cf](https://github.com/jrhubott/music-assistant-frontend/commit/d15a5cfe2d6e98e2c48ff9c11aa7b7481d131543))
- Combine Sendspin speakers into a stereo pair (#3253) ([7bd92a9](https://github.com/jrhubott/music-assistant-frontend/commit/7bd92a942bb3e15d16fd0c50b6f6ca7c0d60cfc5))
- Hold the timeline while an announcement interrupts the queue (#3258) ([b4f8556](https://github.com/jrhubott/music-assistant-frontend/commit/b4f85569c05e21618ca0ced03702248e48b3d6af))
- Filter plugins by what they do (#3254) ([5279799](https://github.com/jrhubott/music-assistant-frontend/commit/5279799977dbb44df5b0fa133c6b3d87a7d6df87))
- Use the new names Home Assistant Link and Home Assistant app (#3260) ([0e2c656](https://github.com/jrhubott/music-assistant-frontend/commit/0e2c6563cbafb1a99c726b6c8b37d323310f5b6a))
- Connect Home Assistant before setting up remote access in the setup wizard (#3259) ([0752a39](https://github.com/jrhubott/music-assistant-frontend/commit/0752a39a04790b5e7c1f98347fe8bf5aca3dacfa))
- Make the setup wizard's network step only about remote access (#3255) ([9f55283](https://github.com/jrhubott/music-assistant-frontend/commit/9f55283c29cda1da6635f0fe08d4f9f4f31e5be7))
- Show the AI from Home Assistant on its settings page (#3257) ([b6569f6](https://github.com/jrhubott/music-assistant-frontend/commit/b6569f6588d93910abc522355832d85d98447c56))
- Add an AI page to the settings (#3256) ([8f767d0](https://github.com/jrhubott/music-assistant-frontend/commit/8f767d092748b973edaeb600ef5b95aa8cf6a463))

## 2.11.0.dev202611191735

Built 2026-11-19 17:50 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/ae59f69dd7c981456270ee099e2d19780657ec78) (ae59f69dd)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2f8877c5556938eb0d2ddac6289160ec0b602c9b) (2f8877c55)

### Server: 6 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/18e180904469...ae59f69dd7c9))

- Name the headphone zone of a Sonos speaker apart from the speaker ([1e02ccf](https://github.com/jrhubott/music-assistant-server/commit/1e02ccf2c1dccb5e7ac9ca75b1395f70cb70b7cd))
- Hold the queue's position while an announcement plays (#7847) ([0af34ba](https://github.com/jrhubott/music-assistant-server/commit/0af34bac92f7c552cc37207078e6815e5128a6fd))
- Show remotes and volume knobs on Sendspin as controllers (#7966) ([f220f63](https://github.com/jrhubott/music-assistant-server/commit/f220f63bdf35f68c2cce2a69f87ad0728bd43bdc))
- Stop a WiiM on squeezelite from pausing what plays right after a stop (#7968) ([54d1972](https://github.com/jrhubott/music-assistant-server/commit/54d1972b82da3a0cf815f46f25f7a683387df8ad))
- Let every provider declare what it offers in its manifest (#7965) ([f7f46ff](https://github.com/jrhubott/music-assistant-server/commit/f7f46ff0055a4f4545f6bfa5cc70308ed5094873))
- Bump aioslimproto to 3.6.8 (#7967) ([2506795](https://github.com/jrhubott/music-assistant-server/commit/2506795527e19da7c373528e5ebd70184ebc2899))

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/458548af4979...2f8877c55569))

- Show party tips under the QR code and give the leaderboard its own card ([a44d446](https://github.com/jrhubott/music-assistant-frontend/commit/a44d44601899e722e6acc91f28e7792a33e89fab))

## 2.11.0.dev202611191715

Built 2026-11-19 17:35 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/18e180904469d49093ac913857501a2965c4bcac) (18e180904)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/2f8877c5556938eb0d2ddac6289160ec0b602c9b) (2f8877c55)

### Server: no new commits

### Frontend: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/458548af4979...2f8877c55569))

- Show party tips under the QR code and give the leaderboard its own card ([a44d446](https://github.com/jrhubott/music-assistant-frontend/commit/a44d44601899e722e6acc91f28e7792a33e89fab))

## 2.11.0.dev202611191605

Built 2026-11-19 16:23 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/18e180904469d49093ac913857501a2965c4bcac) (18e180904)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/458548af4979d032bc8bfe5716c7605e9f4a3d41) (458548af4)

### Server: 52 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/debde5ce9679...18e180904469))

- Party: add a TV link that shows the dashboard without signing in ([8818815](https://github.com/jrhubott/music-assistant-server/commit/88188151c2b248d83d76781f6182eb07926291a8))
- Give the follow handler tests' stub provider the sources a config update reads ([df61055](https://github.com/jrhubott/music-assistant-server/commit/df61055b318d5af64220b435cff35e36ea66586e))
- Add guest nicknames, shout-outs, reactions and a DJ leaderboard to the party plugin ([7d865c1](https://github.com/jrhubott/music-assistant-server/commit/7d865c16a9fdd238d73cc83e261ae312ca1107ff))
- Pick the models while adding OpenAI Compatible (#7958) ([26b876e](https://github.com/jrhubott/music-assistant-server/commit/26b876e196405854e26a259b2cf417fe5bd0d274))
- Forget a Sendspin device's pairing when its player is removed (#7773) ([3182337](https://github.com/jrhubott/music-assistant-server/commit/3182337bd96e585c39b0213bb75f01dda89fe85b))
- Keep the queue on the new track after Next while the player still reports the old stream (#7955) ([b0553f8](https://github.com/jrhubott/music-assistant-server/commit/b0553f8969459cdf72c79c8ffe6616c5ec7e3347))
- Keep the duplicate album check from freezing a library with many same-title albums (#7956) ([d62d4d5](https://github.com/jrhubott/music-assistant-server/commit/d62d4d5235dfb8ed0c28c2db97179e85e8d1748b))
- Show a connection error instead of "no libraries" when Plex setup cannot reach the server (#7957) ([7500276](https://github.com/jrhubott/music-assistant-server/commit/75002764e5865942053d2c4fc4e3d887e41080b4))
- Stop playback when a music service gives no audio for three tracks in a row (#7945) ([92442c0](https://github.com/jrhubott/music-assistant-server/commit/92442c094382aa1ff5d3b898022575195afd6bc9))
- Add Jellyfin playlist track editing (#7896) ([31a9e32](https://github.com/jrhubott/music-assistant-server/commit/31a9e32aa6230a4b8ee24f9ac6bf8f41f6dec9fb))
- Narrow broad exception handlers in AriaCast Receiver (BLE001) (#7953) ([fad7b80](https://github.com/jrhubott/music-assistant-server/commit/fad7b80504144030bbc2426181bcad829b91d2bb))
- Pair Sendspin players on the Home Assistant host with their local token (#7371) ([ce4f033](https://github.com/jrhubott/music-assistant-server/commit/ce4f0334a0a638d33fb6571e504157393a2fcbbb))
- Keep AirPlay speakers with another sender after it takes them over from a Sendspin group (#7952) ([951e22e](https://github.com/jrhubott/music-assistant-server/commit/951e22e60cc44a05c8cde58b003cb09dd3809343))
- Add lyrics support for Jellyfin provider (#7933) ([8fb733a](https://github.com/jrhubott/music-assistant-server/commit/8fb733a1f0953a7d306b59a91402428a4a8b5d21))
- Add Title Reveal game to Music Quiz (#7852) ([d44cd8d](https://github.com/jrhubott/music-assistant-server/commit/d44cd8d752e02efb7108c6254451467b99a88b09))
- Narrow exception handling in Playlist Metadata (#7929) ([68a68ac](https://github.com/jrhubott/music-assistant-server/commit/68a68acee62cf5b0ba982c0e81692973c59daa79))
- Narrow exception handling in Smart Playlist (#7924) ([4d0ded3](https://github.com/jrhubott/music-assistant-server/commit/4d0ded379417fb9a7b6267ea9eca9e641eeb801a))
- Use lazy log arguments in the remaining providers and turn on the G004 lint rule (#7914) ([c226587](https://github.com/jrhubott/music-assistant-server/commit/c226587de2070caeb2aaa28691c42241221fa7f4))
- Allow source-sharing clients to request guest recipients (#7849) ([6721e27](https://github.com/jrhubott/music-assistant-server/commit/6721e27f7abdcc8d79e667ac97cf9b7cde13da3e))
- Let Discover rows hide fully played episodes and audiobooks (#7898) ([63130f9](https://github.com/jrhubott/music-assistant-server/commit/63130f9912a49ab614831d2853cb7ef7bb75d59d))
- Start checking broad error catches, first batch of providers (#7921) ([10e16dc](https://github.com/jrhubott/music-assistant-server/commit/10e16dcaa9fbf64f2971b1db8e699419322d4f29))
- ⬆️ Update music-assistant-models to 1.1.247 (#7949) ([222258c](https://github.com/jrhubott/music-assistant-server/commit/222258c92f0291139be159d2c33be83a23e72ed2))
- Subsonic: use sonicSimilarity for similar tracks (#7931) ([3a6a60b](https://github.com/jrhubott/music-assistant-server/commit/3a6a60b94da9124f92698de5e943d54013b070da))
- ⬆️ Update music-assistant-frontend to 2.17.375 (#7948) ([498d7a4](https://github.com/jrhubott/music-assistant-server/commit/498d7a4dda1dda5f2029668e8936da942eb5ff47))
- Fetch missing 'now playing' metadata images from Spotify oEmbed API for BBC Sounds (#7883) ([c50632b](https://github.com/jrhubott/music-assistant-server/commit/c50632bd235d8d21f28a80fb6e6e87c765494d3b))
- Narrow BookOrbit broad exception handlers for BLE001 (#7928) ([0d8b2dd](https://github.com/jrhubott/music-assistant-server/commit/0d8b2dd0ce8a78ce952e49566699fb7e410e5777))
- Clearer texts around community providers (#7944) ([847926d](https://github.com/jrhubott/music-assistant-server/commit/847926d6293f667dec340772005e7b0ccafcbeb8))
- Run a provider from its provider or providers folder in dev mode (#7946) ([126c6d6](https://github.com/jrhubott/music-assistant-server/commit/126c6d646ec14ee680e7051258e82dab0a09bac2))
- Explain both routes to someone adding a provider (#7943) ([f3566b2](https://github.com/jrhubott/music-assistant-server/commit/f3566b271fdb2ec0ce1c9b3761f6322363ba166b))
- Let music providers say in their manifest what they offer (#7930) ([451ff48](https://github.com/jrhubott/music-assistant-server/commit/451ff4883141af652101160ae62672ed5d3a8028))
- Show the position in the track on a squeezelite speaker in a Sendspin group (#7942) ([f088901](https://github.com/jrhubott/music-assistant-server/commit/f088901a2fc47cb5161f3bb755d18945b26f7188))
- Read the AirPlay session and stream settings through the player (#7932) ([37d3d8e](https://github.com/jrhubott/music-assistant-server/commit/37d3d8eeabcd264bfc1bc59e90376b2bf1487674))
- Fix a DLNA error at startup for Sonos stereo pairs (#7935) ([dd67435](https://github.com/jrhubott/music-assistant-server/commit/dd67435d1d38048a7e506790f874ad360dda9d88))
- Make the Raumfeld player tests pass in any order (#7940) ([32de8c7](https://github.com/jrhubott/music-assistant-server/commit/32de8c743d19e691ee6baf8ee94aeb38e005370e))
- Play a Sendspin device's line-in without a separate plugin (#7909) ([05f89e6](https://github.com/jrhubott/music-assistant-server/commit/05f89e6823b97e2c5dc26a643b84f334d986cd77))
- Don't treat Sendspin remotes, artwork screens and lights as speakers (#7882) ([6e87e46](https://github.com/jrhubott/music-assistant-server/commit/6e87e463b9e4239ac6627d5a91f088382f446401))
- Show the repeat and shuffle of the queue on Squeezebox and squeezelite players (#7934) ([a2abfe6](https://github.com/jrhubott/music-assistant-server/commit/a2abfe682078c8fb51b3273a6d3f8741a6b2aeab))
- Group the crossfade, volume normalization and self-registration settings by what they do (#7889) ([3cc9d30](https://github.com/jrhubott/music-assistant-server/commit/3cc9d3085572cbbdcbe8dbdd19e9396afce1af07))
- Let a provider serve a page of its own, listed in the app's menu (#7910) ([629ce2e](https://github.com/jrhubott/music-assistant-server/commit/629ce2eb997784584d0288dbcf295f1a7a3d30b6))
- Let a speaker keep its music service stream when it moves to the next track (#7870) ([c6dfc87](https://github.com/jrhubott/music-assistant-server/commit/c6dfc87a0e86a5fa10d49ee3e389dff8b0e72ad6))
- …and more, see the compare link

### Frontend: 12 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/967425ccb219...458548af4979))

- Add guest nicknames, shout-outs, reactions and a DJ leaderboard to the party screen ([19eed8e](https://github.com/jrhubott/music-assistant-frontend/commit/19eed8ed737617b79088793e29519b49c5452985))
- Hide fully played episodes on the Latest podcast episodes row (#3233) ([144001b](https://github.com/jrhubott/music-assistant-frontend/commit/144001bde874993c8dd44daf24cb4d2a4916f261))
- Show controllers in their own section on the Players page (#3252) ([b582530](https://github.com/jrhubott/music-assistant-frontend/commit/b582530da5b739e14d4173c78e603fcb77f62042))
- Use the shared settings card for the links on a player's page (#3251) ([4b91746](https://github.com/jrhubott/music-assistant-frontend/commit/4b91746b6ad10f301aebd11822ca8f871075fcaa))
- Simplify the provider lists to one list per settings page (#3250) ([fc72a49](https://github.com/jrhubott/music-assistant-frontend/commit/fc72a491231c96c4cbc4b6b0786d221e8f53dafd))
- Game interface for Title Reveal game in Music Quiz (#3220) ([b70c16b](https://github.com/jrhubott/music-assistant-frontend/commit/b70c16bf27e6c51b67a0bdb039d91721d87e1874))
- Show what each music source offers, with live sources in the same list (#3245) ([e758762](https://github.com/jrhubott/music-assistant-frontend/commit/e758762e27e6b372d33703ebabd682ab8176230c))
- Give every settings page the same header (#3244) ([74b7ce5](https://github.com/jrhubott/music-assistant-frontend/commit/74b7ce5d4866186d6867ff30dda2b8e23a69b71e))
- Give every settings page an address of its own (#3243) ([02335a4](https://github.com/jrhubott/music-assistant-frontend/commit/02335a4f50938d9a9f56df324f74afc42f6e650b))
- Rework the Profile page around your theme, language and personal settings (#3227) ([86f18b6](https://github.com/jrhubott/music-assistant-frontend/commit/86f18b6340a46252e352bac6060e500c307d2b17))
- Music, Players and System as hub pages, with audio sources under Music (#3236) ([d529814](https://github.com/jrhubott/music-assistant-frontend/commit/d529814a6b6ea61e1550930a7ebf722386b84c21))
- Give Home Assistant its own settings page (#3234) ([59af737](https://github.com/jrhubott/music-assistant-frontend/commit/59af7379dd6ab3834d9283cec73e8dfb6ac0e6a8))

## 2.11.0.dev202611191302

Built 2026-11-19 13:21 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/debde5ce96798f40dbc42db10b8803193c29f588) (debde5ce9)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/967425ccb219e4cf5517be928fa00e741be953ab) (967425ccb)

### Server: 1 new commit ([compare](https://github.com/jrhubott/music-assistant-server/compare/cbefaeff5cf2...debde5ce9679))

- Party: add a lyrics delay for the karaoke dashboard ([484da8b](https://github.com/jrhubott/music-assistant-server/commit/484da8b8825f8ca76b7b71099b812638556317ac))

### Frontend: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/4a9035241e08...967425ccb219))

- Party dashboard: hold the lyrics back by the party's lyrics delay ([4c5f351](https://github.com/jrhubott/music-assistant-frontend/commit/4c5f3516d8b63a10d4fedbdbec27e999a7b21b5b))
- Party dashboard: count down the line after a musical break ([c651bd6](https://github.com/jrhubott/music-assistant-frontend/commit/c651bd604b99f8d6932e1ea901229fcda982aadf))
- Lyrics: finish the word fill before the next line takes over ([019a3c4](https://github.com/jrhubott/music-assistant-frontend/commit/019a3c4239ca02ddaa57663e24218dd88a61a97b))

## 2.11.0.dev202611190614

Built 2026-11-19 06:33 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/cbefaeff5cf24080f13599a7cc5265c9017c53dd) (cbefaeff5)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4a9035241e088841bb5cd16c9924546dd0b2e471) (4a9035241)

### Server: 10 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/ce4e64faf01d...cbefaeff5cf2))

- Keep the speaker's player when its headphone zone is back first ([a702f44](https://github.com/jrhubott/music-assistant-server/commit/a702f4496389548e37158cab416c9b7846c21a4a))
- Give the follow handler tests' stub player the mass a config update reads ([9c39d5a](https://github.com/jrhubott/music-assistant-server/commit/9c39d5abfa511763b8f19a38410d7d8c2013fc7c))
- Let Hue lights follow only Sonos speakers, behind a plugin option ([c911dbf](https://github.com/jrhubott/music-assistant-server/commit/c911dbf81d2ec5d839884781d7ff0cb1a1a9f92c))
- Correct small offsets of a followed speaker at render time ([647d0d4](https://github.com/jrhubott/music-assistant-server/commit/647d0d4684ca946142b12148d22a349c7e13030f))
- Publish the player a light follows in its extra attributes ([200b511](https://github.com/jrhubott/music-assistant-server/commit/200b5111efdcc95714639588f8f8f9d76b3b5e74))
- Add a per-light delay for lights that follow a speaker ([8b9bd93](https://github.com/jrhubott/music-assistant-server/commit/8b9bd93da157928e3694519c9af680f7794a2f17))
- Let a light follow its speaker again once its group regroups natively ([67c6c5f](https://github.com/jrhubott/music-assistant-server/commit/67c6c5f026a1ec7a2a7b19448427b451ba32b1f1))
- Refuse playback commands on a light that follows a speaker ([edf9a75](https://github.com/jrhubott/music-assistant-server/commit/edf9a7587d67ad60e5c0611b89fe308e79acbf2f))
- Turn following lights into Sendspin members once their group moves onto Sendspin ([8c91fca](https://github.com/jrhubott/music-assistant-server/commit/8c91fcab4d702d6acbb49c4685252b096e6fe189))
- Let Hue lights follow a speaker that plays over its own protocol ([d2fa40c](https://github.com/jrhubott/music-assistant-server/commit/d2fa40ca2bca96556144358a5a2cb1c81b4b1b2b))

### Frontend: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e259addc9dc0...4a9035241e08))

- Mark lights that follow a speaker, and say when they cannot follow ([a6627e1](https://github.com/jrhubott/music-assistant-frontend/commit/a6627e1335f90d5bf2dccdb22650b61a23f2180a))
- Show lights that follow a speaker in the audio pipeline ([03052e7](https://github.com/jrhubott/music-assistant-frontend/commit/03052e719b6641848af0a29c88400b732a23aff9))
- feat: show lights in a group apart from its speakers ([b68491b](https://github.com/jrhubott/music-assistant-frontend/commit/b68491b236643df75d375dc8fd72a295a02567ef))

## 2.11.0.dev202611190551

Built 2026-11-19 06:14 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/e493016b53e75e7fe04589e29440fb2a2571ae59) (e493016b5)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4a9035241e088841bb5cd16c9924546dd0b2e471) (4a9035241)

### Server: 9 new commits ([compare](https://github.com/jrhubott/music-assistant-server/compare/ce4e64faf01d...e493016b53e7))

- Give the follow handler tests' stub player the mass a config update reads ([9c39d5a](https://github.com/jrhubott/music-assistant-server/commit/9c39d5abfa511763b8f19a38410d7d8c2013fc7c))
- Let Hue lights follow only Sonos speakers, behind a plugin option ([c911dbf](https://github.com/jrhubott/music-assistant-server/commit/c911dbf81d2ec5d839884781d7ff0cb1a1a9f92c))
- Correct small offsets of a followed speaker at render time ([647d0d4](https://github.com/jrhubott/music-assistant-server/commit/647d0d4684ca946142b12148d22a349c7e13030f))
- Publish the player a light follows in its extra attributes ([200b511](https://github.com/jrhubott/music-assistant-server/commit/200b5111efdcc95714639588f8f8f9d76b3b5e74))
- Add a per-light delay for lights that follow a speaker ([8b9bd93](https://github.com/jrhubott/music-assistant-server/commit/8b9bd93da157928e3694519c9af680f7794a2f17))
- Let a light follow its speaker again once its group regroups natively ([67c6c5f](https://github.com/jrhubott/music-assistant-server/commit/67c6c5f026a1ec7a2a7b19448427b451ba32b1f1))
- Refuse playback commands on a light that follows a speaker ([edf9a75](https://github.com/jrhubott/music-assistant-server/commit/edf9a7587d67ad60e5c0611b89fe308e79acbf2f))
- Turn following lights into Sendspin members once their group moves onto Sendspin ([8c91fca](https://github.com/jrhubott/music-assistant-server/commit/8c91fcab4d702d6acbb49c4685252b096e6fe189))
- Let Hue lights follow a speaker that plays over its own protocol ([d2fa40c](https://github.com/jrhubott/music-assistant-server/commit/d2fa40ca2bca96556144358a5a2cb1c81b4b1b2b))

### Frontend: 3 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/e259addc9dc0...4a9035241e08))

- Mark lights that follow a speaker, and say when they cannot follow ([a6627e1](https://github.com/jrhubott/music-assistant-frontend/commit/a6627e1335f90d5bf2dccdb22650b61a23f2180a))
- Show lights that follow a speaker in the audio pipeline ([03052e7](https://github.com/jrhubott/music-assistant-frontend/commit/03052e719b6641848af0a29c88400b732a23aff9))
- feat: show lights in a group apart from its speakers ([b68491b](https://github.com/jrhubott/music-assistant-frontend/commit/b68491b236643df75d375dc8fd72a295a02567ef))

## 2.11.0.dev202611190449

Built 2026-11-19 05:09 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/ce4e64faf01d82e8d056de264631f115cfc07f2f) (ce4e64faf)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/e259addc9dc09f6c158d2eb66b713870d0a7bf3b) (e259addc9)

### Server: no new commits

### Frontend: 18 new commits ([compare](https://github.com/jrhubott/music-assistant-frontend/compare/a64dad67dd8d...e259addc9dc0))

- Party dashboard: highlight lyrics word by word ([438d2a4](https://github.com/jrhubott/music-assistant-frontend/commit/438d2a4d934a3bb743447d5dbf19249f0c29ab7f))
- Always show the close chevron on the fullscreen player (#3248) ([41d6ce3](https://github.com/jrhubott/music-assistant-frontend/commit/41d6ce327f8b13068657dcc524d9af9a4b9e43f7))
- System becomes a hub, with all log levels on Diagnostics (#3231) ([00afb7a](https://github.com/jrhubott/music-assistant-frontend/commit/00afb7aa7861337f0ccdb6a784be0e0334c0b6da))
- Library options under Music sources and metadata settings under Metadata sources (#3229) ([40aabe0](https://github.com/jrhubott/music-assistant-frontend/commit/40aabe0bd59ebc4493d9d6d254424b38e872080d))
- Connect Home Assistant from the setup wizard (#3238) ([055302a](https://github.com/jrhubott/music-assistant-frontend/commit/055302a2c42900b9b79263b1f7caab666e74f963))
- Group devices on the Players page and add a Playback page (#3226) ([1079b78](https://github.com/jrhubott/music-assistant-frontend/commit/1079b78e8d6ac9bb8b4e9777434c2590c3225537))
- Offer the apps that play to Music Assistant in the setup wizard (#3237) ([ef77496](https://github.com/jrhubott/music-assistant-frontend/commit/ef774962a14dabe13c226ace9fd6f0b3a523b53d))
- Show the network settings together on one Network page (#3223) ([b8a45d6](https://github.com/jrhubott/music-assistant-frontend/commit/b8a45d6f74d82ad00006907a408cc222c9843eb9))
- Audio analysis and background tasks each get one place in Settings (#3222) ([94d421e](https://github.com/jrhubott/music-assistant-frontend/commit/94d421ebac83a7f3e225218d59b2bcc16a0a2e4e))
- Open the page a plugin serves from the main menu (#3241) ([dea7a0e](https://github.com/jrhubott/music-assistant-frontend/commit/dea7a0e1e51653cf4da33cc037c55757243febb3))
- Fix the volume slider ignoring the mouse on touchscreen PCs (#3242) ([769fe42](https://github.com/jrhubott/music-assistant-frontend/commit/769fe42f8db4c5aebf7f780fdff9d4ad310352e0))
- Split off an output from its own row in the player settings (#3247) ([fd83953](https://github.com/jrhubott/music-assistant-frontend/commit/fd8395337958c90ee6a12b002974d818a74c7857))
- Chunk oversized API commands over remote access (#3160) ([0ff5e50](https://github.com/jrhubott/music-assistant-frontend/commit/0ff5e50cf59002f7ce26e5eceb32460db2135337))
- Open author and narrator pages under Audiobooks, link them in collections (#3235) ([66ccaa2](https://github.com/jrhubott/music-assistant-frontend/commit/66ccaa260d39d3a679526b98a2325de66861e970))
- Show the right items after changing a Discover row's source filter (#3232) ([4e0f7b0](https://github.com/jrhubott/music-assistant-frontend/commit/4e0f7b038181b123769a718663fba8b87a1e2913))
- Leave switched-off EQ bands out of the graph's total line (#3239) ([63dfec7](https://github.com/jrhubott/music-assistant-frontend/commit/63dfec7360648e0c1a18c641e5d7f890ca41017a))
- Drag the Marketplace rows with the mouse (#3230) ([8de6dc1](https://github.com/jrhubott/music-assistant-frontend/commit/8de6dc19675cd296e9c139db37d3ae6dd04ab45b))
- Load no remote images from provider text (#3240) ([3dc7881](https://github.com/jrhubott/music-assistant-frontend/commit/3dc78811fcf49a0b65a9a04d4da156c2b2c6d18e))

## 2.11.0.dev202611190411

Built 2026-11-19 04:35 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/ce4e64faf01d82e8d056de264631f115cfc07f2f) (ce4e64faf)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/a64dad67dd8d5fefbb568816a17d28c7b6dc2c50) (a64dad67d)

## 2.11.0.dev202611181538

Built 2026-11-18 16:04 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/b0775eb0acec3bd180d1d7e0a06e953856271a61) (b0775eb0a)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4cec1f1240a3312392a2616b2951c931ade4d735) (4cec1f124)

## 2.11.0.dev202611180513

Built 2026-11-18 05:39 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/13eba7e043a631c428edd629b300785194305460) (13eba7e04)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/4cec1f1240a3312392a2616b2951c931ade4d735) (4cec1f124)

## 2.11.0.dev202611180002

Built 2026-11-18 00:18 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/91c0e2eef7002f807096ac179b8fdf99d893a670) (91c0e2eef)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ba909c45619746df7771d5c254c692fe30256156) (ba909c456)

## 2.11.0.dev202611171550

Built 2026-11-17 16:13 UTC from:

- server [`edge`](https://github.com/jrhubott/music-assistant-server/tree/bbf18ba1b89a25a600b8f93101991e8c6da77f48) (bbf18ba1b)
- frontend [`edge`](https://github.com/jrhubott/music-assistant-frontend/tree/ba909c45619746df7771d5c254c692fe30256156) (ba909c456)

## 2.11.0.dev202611171437

Built 2026-11-17 15:03 UTC from:

- server [`feature/hue-grouped-follow`](https://github.com/jrhubott/music-assistant-server/tree/484413f52b2188bcb8f49f99b18f1366037aab6c) (484413f52)
- frontend [`feature/light-followers`](https://github.com/jrhubott/music-assistant-frontend/tree/a6627e1335f90d5bf2dccdb22650b61a23f2180a) (a6627e133)

## 2.11.0.dev202611170459

Built 2026-11-17 05:20 UTC from:

- server [`feature/hue-grouped-follow`](https://github.com/jrhubott/music-assistant-server/tree/ea8101f0e9239abd09ada434db0829ac79f19bd2) (ea8101f0e)
- frontend [`feature/light-followers`](https://github.com/jrhubott/music-assistant-frontend/tree/dc196c718495b83d06bbd795ffad6f7e62c1bf7b) (dc196c718)
