from pathlib import Path
r=Path('outputs/Falcon-Prep')
p=r/'friend/README.md'
s=p.read_text().replace('## Start again','''## Watch one exchange

Click **Try a conversation**. He looks up to listen, glances aside to think, then turns his gaze back as he answers. This rehearsal uses a built-in voice clip. It never opens the microphone or calls the API. **End rehearsal** stops it. To try an unscripted question in Live mode, type and press Enter, or choose **Talk** and then **Send voice**. Talking uses the laptop microphone. A typed question skips the listening phase.

The speaking expression starts on playback and uses a repeating pattern of eye movements. The accents are approximate. They are not tied to individual words. A direct gesture like Poke poke or Goodnight takes priority over the speaking expression. **Stop** interrupts the current turn. Open **Eye displays** to see the requested expression, even without a board.

## Start again''')
s=s.replace('## Development','''## Optional physical eye test

1. Finish the [eye checks](../controller/Eyes.md) with the updated **eyes** or **eyes_n16r8** firmware, chosen for the verified board. Use the same verified USB and display power arrangement. Keep lamp and motor drivers disconnected. In the bench console end any effects, exit Quiet, center the preview, wait for the pose to finish and disconnect the console from USB.
2. Open [the local companion](http://127.0.0.1:8794/) in a browser with Web Serial support. Select **Eye displays → Connect eyes** and choose the dedicated controller. Opening the port can reset that board. The page waits for both compatible FALCON2 and FLOOK1 reports before sending any cue. If it refuses the link, check the firmware profile, connection, pose and console first.
3. Start **Try a conversation**. Watch both displays from the front. Expect wider pupils, an upward glance, then a forward gaze with small movements. Press Stop while he speaks and check both eyes return to rest. Repeat with a real question. Confirm the same behavior in the mounted face. Watch for visible lag, clipping, flicker and resets.
4. Choose **Goodnight**, then **Disconnect eyes** while the eyes are closed. With the controller still powered and responsive, expect the normal face to return after 1.5 seconds from the last accepted cue, plus display refresh. Hiding the tab also closes the link. Reconnect manually. The laptop preview can stay asleep after disconnect. If anything disagrees, record it before further integration.

The browser sends only one of eight predefined gaze IDs. The firmware repeats the motion locally. The USB link never sends audio, chat text, lamp or motor commands. A board reply confirms software state only. Always inspect both panels. The controller drops stale cues in its normal loop. This is not a separate power protection circuit.

## Development''').replace('change app.js, Page.template or puppy.js','change app.js, expressions.js, Page.template or puppy.js').replace('For an optional rebuild, put','For an optional rebuild, keep the adjacent controller folder, use a C++17 compiler, put')
s+='''

The rebuild samples the controller’s [animation functions](../controller/src/conversation.h) every 50 ms. The browser uses those values for gaze, eyelids and pupil size on the illustrated dog. Physical panels render their own pixels. To rerun the browser tests use Node with jsdom 24 and run `node test.cjs` and `node link-test.cjs` in this folder. The [controller suite](../controller/rehearsal/run.py) covers the firmware logic separately.
'''
p.write_text(s)
p=r/'controller/Eyes.md'
s=p.read_text().replace('The separate laptop chat has no hardware access.', 'After these checks, the [laptop companion](../friend/README.md) can optionally drive just the screens through the eyes-only firmware. Disconnect the bench console first.')
s+='''
## Conversation interface

The updated eyes-only builds emit `FLOOK1 ready expression` alongside normal reports. The companion accepts only a centered, idle state with the lamp output disabled and dual display capability enabled. Unrecognized or incompatible builds stay disconnected. No expression commands are accepted by the bench, lamp or combined optics profiles.

| LOOK value | Requested appearance |
|---|---|
| 0 | Rest |
| 1 | Listening |
| 2 | Thinking or preparing a reply |
| 3 | Speaking |
| 4 | Double poke gaze |
| 5 | Sleep |
| 6 | Wake |
| 7 | Curious head tilt gaze |

The browser renews a fixed cue about twice per second. Renewals do not restart its animation. Without a renewal for 1,500 ms, the board's next normal loop returns to rest. The controller accepts STOP, QUIET and FACE from the bench protocol to interrupt the effect. The companion sends only LOOK values. Panel timing, USB latency and visible results remain to be checked on real hardware.
'''
p.write_text(s)
p=r/'START.md'
s=p.read_text().replace('## Eye rehearsal','''## Conversation and eyes · December 13

[Open the companion](http://127.0.0.1:8794/) · [Start on Mac](friend/Start.command) · [Offline rehearsal](friend/index.html) · [How to test physical eyes](friend/README.md)

Click **Try a conversation** to rehearse without a microphone or billable request. The optional USB link is for the verified eyes-only build, after standalone panel checks. The lamp and neck remain simulated in chat.

## Eye rehearsal''')
p.write_text(s)
p=r/'Bench.md';s=p.read_text().replace('### Eye check\n','''### Eye check

After standalone display tests, follow the [conversation test](friend/README.md). Close the console USB connection before selecting the same board in the companion. Only the updated eyes-only firmware advertises this feature.
''');p.write_text(s)
p=r/'controller/Checks.md'
s=p.read_text()+'''
## Conversation tests · December 13

The controller suite tested eight fixed expressions at 1,920 sample times across timer rollover, cue renewal, interruption, profile checks and loss of updates. The browser tests simulated missing, incompatible, stale and unconfirmed serial reports. A simulated model reply containing command text had no effect on the hardware command list. The local rehearsal and one live typed exchange were also exercised in a browser through speech playback and interruption. No physical board or microphone was used in these tests.
'''
p.write_text(s)
