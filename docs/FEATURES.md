# Kalami feature survey

Source: release notes of four open-source Telegram clients (GPL), pulled from their GitHub releases.

| project | releases read |
|---|---|
| Forkgram/TelegramAndroid | 200 |
| Nekogram/Nekogram | 61 |
| NextAlone/Nagram | 58 |
| TeleTux/TeleTux | 37 |

Releases read: **356**. Distinct changelog lines: 1222. Distinct mod features after dedupe: **371**.

## How to read this

- **P1** = fits the Gold-style settings menu, cheap to wire into existing client code, no new server or paid API.

- **P2** = useful but needs real new code paths (new screens, storage, media pipeline).

- **P3** = needs infrastructure we are not paying for (proxies, AI keys, push server) or is out of scope for this release.

- "in base" means the Nekogram base we build on already implements it, so it ships in the first Kalami build.


## Chat screen customization (140)


**P1**

- a new option to display seconds in messages
- Remote Chat Extra Buttons
- Send media from webpage to chat
- 'add to folder' menu entry in chat profile
- A little fix of the Hide title item from the Chat Menu
- a new ability to delete all your messages in a group chat
- add live message previews to chat settings
- add recent chats option in sidebar and update back button popup position
- add reload messages button in chat activity action bar
- add transparent navbar option for chat activity
- can disable premium star in chat
- Chat settings: new "Also hide replies to blocked users" option, which hides replies to a blocked user together with their messages
- Chat settings: new "Always send videos in HD" toggle
- Chat settings: new "Ask before sending GIF" and "Ask before sending sticker" toggles that show a confirmation dialog
- Chat settings: new "Global disable link previews" toggle
- Chat settings: new "Hide side share button" toggle
- Chat settings: new "Remove message tail" toggle
- ChatRightsEditActivity Open User
- Chats: the system Back button is no longer ignored while a bot keyboard is persistent
- Communities: a community opened as a chat no longer shows the stories row when only your own stories are active, so its avatar no longer overlaps the action bar
- Communities: new setting for what happens when you tap a community avatar — always open the community, always jump into the chat, or open the community page only when tapping the a
- Communities: new toggle to disable community chat grouping
- disable chat list swipe gesture
- disable double tap when selecting
- Disable Emoji Draw Limit
- double tap to edit sent messages
- Fixed crash when forwarded story is in a chat
- Fixed detached views keeping old chat pages alive when a chat background is rebuilt, e.g. when a foldable is folded or unfolded
- Fixed the recent chats page losing its top margin
- Fixed the recent chats page not swiping
- Fixed the selected tab in recent chats scrolling off screen
- Forums: typing indicators now show in every topic of a group instead of only the last one
- hide bot button in input field
- hide message seen tooltip
- Interface: larger emoji size; font size and bubble radius are restored to the stock defaults, which previously left new installs with a smaller font and nearly square bubbles
- Interface: the chat list no longer keeps an empty strip at the bottom when the main tabs are disabled, and a restart is suggested after changing the tab style
- Long press on "Chats" will open the Saved Messages
- material design 3 chat header
- Message settings preview: channel avatars are no longer blurry
- Moved hard-coded texts to string resources, including the notification channel name, story privacy dialogs, forward options and the location picker
- Only Show Built-In Emoji
- Privacy: with "Disable Sharing" enabled in a private chat, long-pressing to select text no longer offers Copy or Select All
- Profiles: new "Info" entry in the options menu to view the JSON details of a user or a chat
- Real hide time for stickers
- Returned missed items to main menu for creating secret chats and channels
- revert: Show Premium Star In Chat
- Rich messages: photos inside rich text messages now respect protected content and the private-chat "Disable Sharing" setting, hiding "Save to Gallery" and other entries and enablin
- shortcut to clear cache for current chat
- Show Forum As Normal Chat
- Show new emojis in Gboard
- Show Online Status In Chat
- Show Recent Chats in Sidebar
- show user icons in chats list
- Support Drag Event in ChatActivityEnterView
- support forward to chat when long press link

**P2**

- copy sticker as sticker or photo
- Copy Sticker Set
- support choose new sticker short name
- a new ability to fast forward a media from webpages
- a new ability to group media from different messages into the albums
- a new ability to select the all messages between 2 selections from the bar
- a new setting to show a full list of the recent stickers
- ability to change size of stickers. (Inspired by Nekogram.)
- ability to disable updates
- ability to open the calendar from a long click on the floating date
- add configurable input text animations
- Add details to service messages
- add option to remove favourite stickers from recent stickers
- Added buttons for backward and forward steps to audio player
- After jumping to a pinned message, the page-down button returns to the message you were reading instead of the newest one
- allow long press text selection in restricted channels when forceCopy is on
- Allow replacing forward with quick forward menu
- an ability to seek voice messages and save them through the panel, which opens by clicking on the top bar
- an ability to send stickers without sound
- an experimental initial implementation of the in-app updater
- an experimental online statuses
- Applied the official hot-fix for animated stickers
- Auto Translate
- Bot forums: updateMessageID is read before processing updates when creating a topic, so the typed or forwarded message lands inside the new topic instead of outside it
- Bot 论坛：创建话题时先读取 updateMessageID，输入或转发的消息会正确落在新话题内，不再发送到话题外。
- Channel direct messages: users who never subscribed now show "Ban" instead of "Unban"
- Choose camera before recording video messages
- core: update to 10.1.1 (3926)
- Custom Edited Message Notice
- custom quick reply
- custom summarize text button status
- disable channel fast Stars reaction
- Fixed a crash from forwarded messages
- Fixed an ability to Fast Forward albums
- Fixed translating long messages with Google Translate
- i18n: New Crowdin updates
- Login: the email code and two-step verification email screens show the localized "Email not allowed" message instead of a generic error
- Media filters in messages search
- Message Filters
- Messages: reverted the automatic comma after mentions
- open sticker owner profile
- optimize video decode error dialog message
- option for interval of updates check
- pangu work at editing messages too
- Preserve text formatting in translation
- Profile: registration date estimation now uses the Nnngram table, and new accounts show the registration date in the local timezone
- Protected messages can be replied to from the message menu again
- select duration when restricting/banning user from delete message button
- Set "delete own messages" to only delete messages before a date
- Set A Reminder By Click Message
- Set only delete messages before a date
- show forwards count
- show icon for edited messages
- Show joined date in menu
- Show Quick Reply In Bot Commands
- Show Recent Online Status
- show user registration date

**P3**

- add ColorOS AI in the editor and text selection and long-click to share photo
- add HyperOS AI in editor and text selection

## Themes and interface (47)


**P1**

- "Cloud settings" has a new "Backup theme data" toggle
- Adaptive dialogs no longer crash when the theme has no window animations
- Chat time hints now use the Liquid Glass effect
- Experimental settings: new "Use system notification color" toggle for the notification icon; a restart is required after changing it
- initial support of Themed Icons (Android 13+)
- Monet themes: fixed the unregistered overlay receiver, refreshed Monet colors, and restored the stock theme styling
- N-Config, Network Log, the regex filter editor and the recent chats menu on long-pressing Back now use the Liquid Glass style
- Stability: fixed possible null pointer crashes when rebuilding the regex filter cache, reading emoji theme preview colors, and processing child views in themes
- Wallet: wallet addresses can now be opened in a blockchain explorer from the options menu of the wallet send screen

**P2**

- add option to disable pull-down search bar expansion on home page
- always show story save icon
- Attempted to fix application name and icon for f-droid releases
- colorize admin title
- custom dialogs menu
- Default Delete Menu
- Dialogs: added a "My Profile" entry to the options menu
- Disable Action Bar Button
- disable glare effects
- disable gooey avatar animation
- Disable Predictive Back Animation
- Experimental settings: new "Show icon instead of channel alias" toggle
- Fixed a crash on launch when the main tabs are disabled and animations are off
- Fixed the account page in Android system settings showing the old icon
- Fixed the icon color filter not applying after switching to a static send icon
- Fixed the playback speed icon lagging one step behind in release builds
- Fixed wrong button background and icon colors in the attachment menu
- flat and glass launcher icon sets
- Forums: new "Sidebar" topics layout, selectable per group along with Default, Tabs and List
- Fullscreen video in landscape now uses the hidden navigation bar area instead of leaving a black band
- Interface: search header keeps its background under Material Design 3, switches regain their icons, and empty lists in the group creation screen show proper touch feedback
- Move the fullscreen button to the progress bar when playing video
- On Android 12 and above, the splash screen follows the selected launcher icon
- option to disable Gooey avatar animation
- QR codes: the QR glass effect now follows the "Disable glare effects" setting
- Quick menu to search photos using Google Lens
- refactor: remove back end spring animation logic from ActionBarLayout
- restart app in debug menu
- Smoother warm-start splash animation
- spring animation
- 🍻 feat: Center title in action bar
- 🏪 Telegram Business Menu

**P3**

- Fixed crashes from the proxy button on the login screen and the menu on the privacy users screen
- Pre-Liquid Glass version with fix TLS fingerprint detection in MTProto proxy ClientHello
- Stability: fixed the AI feature on ColorOS 17 and the text field animation glitch on some ColorOS devices
- 稳定性：修复 ColorOS 17 上 AI 功能异常，以及部分 ColorOS 设备上输入框动画显示异常。

## Home screen: tabs, folders, side menu (31)


**P1**

- Avatar corners are now an adjustable percentage with a live preview in General settings, replacing the old "Square avatar" switch
- Folder options that are not previews moved to the Dialogs settings page
- folder support add all forums
- hide mute all in filter
- hide tab permission warnings
- Ignore Folder Count
- option to move folder tabs to the bottom
- Settings: folder tabs, double-tap action and the action bar now have live previews, so changes are visible immediately
- 📁 Folder Tags

**P2**

- a new option to disable thumbnails in the dialog list
- custom forum tabs style
- Support filter search by types
- a new ability to set a custom title of the main view
- a new setting to disable flipping through photos by tapping on their edge
- ability to open the Archive on pulldown
- add tab indicator outline option
- add tab style options
- Editing a motion photo with drawing, cropping or filters now keeps the full resolution
- Enable share identity in custom tabs
- File saving falls back to a writable directory when the configured storage path cannot be written to
- Improved call connection stability on Wi-Fi
- Main Tabs Style
- Profile: the channel-only "Set as Main Tab" option is no longer shown for supergroups, and gift reordering no longer shifts the gifts
- Regex filters now detect complex patterns and time out slow matches, warning about expressions that could freeze the interface
- Stability: fixed localization loading across multiple namespaces and the Nagram localization file failing to load
- support pin users in direct share
- 🍻 feat: Added duration info in Shared Voices tab
- 🍻 feat: Disable flip avatars by tapping

**P3**

- manually test ping when adding a proxy server

## Special features (30)


**P1**

- Groups: your own participant info is loaded automatically when the member list hides participants, so it is no longer missing from the shared media lists
- option to hide channel bottom buttons

**P2**

- Disable Bot Open Button
- streaming video with external player
- Add JSON editor for custom URL inline bot rules
- Channels: the bottom button can be set to mute, discussion or hidden, and discussion opens the linked group
- days of week to schedule time picker
- Disable Preview Video Sound Shortcut
- Offline translator
- Passkeys: sessions and passkeys can now be exported and imported via QR code, so you can sign in on another device by scanning
- refactor(ui): Rewrite the bottom popup logic using ItemOptions in Settings and Profile
- Streaming videos in other apps
- support of Hidden Mode for Accounts
- Support the operation of disabling the favorite shortcut label
- to fix link preview automatically

**P3**

- can only save proxy when use proxy url
- add AI translation prompt controls
- Add Back Disable Proxy When Vpn Enabled
- add LLM translator
- disable ai editor
- Experimental WebSocket proxy
- Fixed fetching the Gemini model list for LLM translation by using Bearer auth, with support for multiple keys
- Fixed IPv6 proxy connectivity issues
- Language: each suggested language is offered only once, so toggling a proxy no longer brings the prompt back, and it is skipped if you picked a language yourself or use a custom la
- Proxy: fixed automatic proxy switching not working
- Proxy: fixed the share button in the proxy list
- quickly share proxy
- rewrite LLM translator with multi-format support and new providers
- to disable AI Editor

## App lock / passcode (6)


**P1**

- a new setting to show a notification content even with the locked application
- an experimental ability to set a separated passcode for each account
- Make code blocks clickable
- set passcode for each account
- support disable passcode unlock system ui by xtaodada
- support unblock deleted users

## General settings (10)


**P1**

- a permanent notification in foreground on Oreo+ from Telegram-FOSS
- And you always can disable it in Settings → Notifications and Sounds → Keep-Alive Service
- auto-cleaning of downloaded files from auto-updater
- Calls: fall back to a plain call notification when CallStyle is rejected, and restore call vibration on Android 13 and above
- Fixed the popup notification close button being invisible
- Forkgram has to show you this notification to keep the background service running

**P2**

- Localization: removed the deprecated unofficial language packs (moecn, taiwan, ja_raw) and synced the latest Crowdin translations
- Probably fixed a battery drain while GIFs/videos are displayed
- Support reordering accounts
- The target language picker marks the default option

## Messages, notifications, stories, downloads (44)


**P1**

- Deleting a downloaded file is now offered in every message menu, including albums and messages that are still downloading
- Faster download speed
- hideProfIlePhone
- Rich messages: deleting a downloaded file now falls back to the non-cache path, so it works when the file is missing from the cache directory
- Rich messages: long-press a downloaded document in a rich message to delete the downloaded file from the options menu, with a confirmation dialog
- Selected protected audio and documents no longer offer "Save to Music" or "Save to Downloads"
- The profile gallery no longer creates blank pages for removed chat photos

**P2**

- Enhanced Video Bitrate
- a new setting to use the system camera for the photos
- add experimental system photo picker compatibility
- add notice when drag more than 1 file to EnterView
- Add spoiler option to photo viewer
- always show edit cover button when send video
- an experimental ability to filter photos in Shared Media. (Only for private conversations and channels.)
- Calls: audio is routed through communication devices on Android 12 and above, adding support for LE Audio headsets
- Default Hls Video Quality
- Disable Gifts in Profile
- disable profile suggestion
- Disable Stories
- enable high-quality photo loading in ArticleViewer
- Faster upload speed
- Fixed auto-play and progress display when "Play GIFs as videos" is enabled
- Fixed video scaling issues in landscape
- Group Profile Show Linked Channel Info
- option to disable trigger video by volume change
- parse flac and ogg audio file
- photo view set avatar
- Play videos in full screen in landscape mode
- profile show restriction reason
- Profile: the stories tab is no longer shown on the profile page when stories are disabled
- Send high quality photos by default
- Send Mp4 Document As Video
- send ogg as audio
- show event log at profile activity
- Support open direct in channel profile
- Support Save Live Photo
- Support sending videos up to 4K resolution
- Support sending videos with original quality
- Upload speed booster
- Video: fixed video scaling overflowing the screen in landscape by using the container's actual measured height
- 通话：Android 12 及以上改用通信设备（communication device）路由音频，支持 LE Audio 耳机。
- 🍻 feat: story video change quality no need premium

## Profile appearance (9)


**P1**

- disable profile avatar blur
- Hide title and avatar in dialog

**P2**

- support copy fragment username
- User Nickname As Custom Title
- Fixed custom avatar corners not scaling before the view size is known
- Fixed incorrect display of the Square Avatars setting at the first launch of the application
- Moved changing of your phone/username/bio to a long-tap menu on your avatar
- Selection settings now open a titled picker that marks the current option
- Show Square Avatar

## Backup and restore (2)


**P2**

- Backup Neko Settings with Cloud Settings
- Translation: restored the Yandex translation provider

## Other (52)

- Trend Recommendations Optional Disable Related Features
- disable repeat in channel
- add back payment form
- disable in-app browser google safe browsing
- disable web auto login
- Disabled new passkeys
- a new ability to copy links without the protocol
- Temporary disabled the ability to send your geolocation, sorry
- You can hide it with Android settings
- ability to mention users by name
- a new setting to return the sensitive data
- a new ability to copy the ID of the users
- ability to copy an url from the inline button
- Channels: new "Hide channel gift button" toggle
- Synced the latest Crowdin translations
- Instant View: links opened from Instant View now respect the in-app browser settings and per-domain exceptions instead of always using the in-app browser
- Localization: synced the latest Crowdin translations
- support for sign v3
- Settings search: fixed the LOC_ERR localization error during search
- Localization: remaining user-visible NekoX names replaced with Nagram, and a fixed comma separator is used when number rounding is disabled
- add comma after mention
- add configurable switch style
- chore(settings): add platform param to nasettings link
- support network logs
- Support UnifiedPush WebPush
- custom ip strategy
- add deeplx formality configs
- support new markdown parser
- add DeepLX translation provider
- Add edge to edge support in n-settings
- Hide Instant Camera
- Disable Premium Send Todo
- Custom Player Decoder Mode
- Disable contact phone number sharing prompt
- show participant count when clicking invite link
- support running on Xiaomi Mix Flip's secondary screen
- Custom Search Hashtag Default Page
- deep link for send logs
- Disable Channel Mute Button
- 🍻 feat: disable click command to send
- 🍻 feat: Disable Dialogs Floating Button
- 🍻 feat: search config
- merge(lang): Turkish translation
- Long click to open channel in send as select
- support setting link
- Hide Premium Only Channel
- add qr scaner in session activity
- Custom Artwork Api
