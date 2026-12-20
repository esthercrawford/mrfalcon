# Meet Mr Falcon

Open [the local companion](http://127.0.0.1:8794/) while the server is running. Click **Hear his voice**, then **Poke poke**. For a quick conversation try “My imaginary frog is named Pickle” followed by “What was my frog’s name?”

In Live mode, select **Cedar · paid** or **Marin · paid** and click **Hear his voice** or **Replay**. These options send Falcon’s reply text to OpenAI for AI speech. The last 24 audio segments are cached in memory until Clear chat or reload. The local voice is the default. **Try a conversation** always uses the offline recording.

## Watch one exchange

Click **Try a conversation**. He looks up to listen, glances aside to think, then turns his gaze back as he answers. This rehearsal uses a built-in voice clip. It never opens the microphone or calls the API. **End rehearsal** stops it. To try an unscripted question in Live mode, type and press Enter, or choose **Talk** and then **Send voice**. Talking uses the laptop microphone. A typed question skips the listening phase.

The speaking expression starts on playback and uses a repeating pattern of eye movements. The accents are approximate. They are not tied to individual words. A direct gesture like Poke poke or Goodnight takes priority over the speaking expression. **Stop** interrupts the current turn. Open **Eye displays** to see the requested expression, even without a board.

## Start again

* On this Mac, double-click Start.command in Finder. Keep the Terminal window open. Control-C stops that server. If port 8794 is already in use by Mr Falcon, open the local companion above.
* If the selector only offers **Offline demo**, start the launcher from a terminal with your existing OPENAI_API_KEY environment variable. Never paste a key into the chat. A Python 3 installation is required for the server. From this folder, `python3 -B server.py --open` works without the optional voice engine.
* For a no-setup rehearsal, open index.html directly. It includes the 3D model, scripted lines and nine AI voice clips. Open the actual file in a browser after extracting the ZIP. The artwork falls back to a simpler drawing if WebGL is unavailable.

Select **Live · GPT-6.3 Astra** for an optional higher-cost model. Both live modes can search the web for current information, including weather. Include a city. Sources appear below replies. Search can incur additional API charges. Switching between live models preserves context. Switching to the offline demo clears it.

Try **Drone!**, **Roast beef**, or type “Are you hungry?” in the demo. After five idle minutes following an interaction in an awake, focused preview, Falcon can give one silent double poke and leave a snack request.

## Try it

| Action | What happens |
|---|---|
| Type and press Enter | In Live mode the puppy answers through the OpenAI API. Shift-Enter starts a new line. |
| Talk → Send voice | Grant microphone access when asked. Speak, then send or discard. At 20 seconds recording stops and the clip waits for your decision. |
| Hey Falcon | Optional single wake on browsers with local English recognition. Press the button, then say “Hey Falcon” within 30 seconds. Any following words in that result go into an empty draft. Review and send separately. No background listening. |
| Click his nose or Poke poke | Two eased nods over 5.26 seconds. This gives the impression of a poke with pitch alone. |
| Goodnight → Wake up | Closes his eyes and dims to at most 12%, then restores the prior level. Try typing “dim the light to 35%”. |
| Stop or Escape | Interrupts audio, drops late results and discards unsent recordings. A sent request may still finish remotely and incur charges. Leaving the tab also interrupts the turn. |
| Mute, Replay, Clear chat | Mute keeps text responses. Replay turns sound back on. Clear chat or switching modes clears the conversation in this tab. |

## Data and limits

The browser keeps chat in memory. Only explicit **Send voice** shares the clip for [transcription](https://developers.openai.com/api/docs/guides/speech-to-text). Live questions share the current message or transcript and up to 12 preceding completed API exchanges with OpenAI. Replies use [the Responses API](https://developers.openai.com/api/docs/guides/conversation-state) with store disabled. Normal API billing and provider data policies apply. Gesture buttons and basic typed commands run locally and are excluded from that history. No app transcript or audio files are saved.

The server listens on this laptop at 127.0.0.1 only. Defaults are gpt-5.4-mini and gpt-transcribe, configurable with FALCON_MODEL and FALCON_STT. The original workspace has a local Kokoro voice. Its model weights are excluded from the portable kit. Without local speech support, choose a paid voice in Live mode or read the reply. The included clips remain playable. Try a regular desktop browser if the embedded browser blocks audio or recording.

This is a character study. It cannot command a motor, change the physical light or test real-world clearances. The [bench controls](../console/index.html) are separate. Onshape remains the mechanical reference.

## Optional physical eye test

1. Finish the [eye checks](../controller/Eyes.md) with the updated **eyes** or **eyes_n16r8** firmware, chosen for the verified board. Use the same verified USB and display power arrangement. Keep lamp and motor drivers disconnected. In the bench console end any effects, exit Quiet, center the preview, wait for the pose to finish and disconnect the console from USB.
2. Open [the local companion](http://127.0.0.1:8794/) in a browser with Web Serial support. Select **Eye displays → Connect eyes** and choose the dedicated controller. Opening the port can reset that board. The page waits for both compatible FALCON2 and FLOOK1 reports before sending any cue. If it refuses the link, check the firmware profile, connection, pose and console first.
3. Start **Try a conversation**. Watch both displays from the front. Expect wider pupils, an upward glance, then a forward gaze with small movements. Press Stop while he speaks and check both eyes return to rest. Repeat with a real question. Confirm the same behavior in the mounted face. Watch for visible lag, clipping, flicker and resets.
4. Choose **Goodnight**, then **Disconnect eyes** while the eyes are closed. With the controller still powered and responsive, expect the normal face to return after 1.5 seconds from the last accepted cue, plus display refresh. Hiding the tab also closes the link. Reconnect manually. The laptop preview can stay asleep after disconnect. If anything disagrees, record it before further integration.

The browser sends only one of eight predefined gaze IDs. The firmware repeats the motion locally. The USB link never sends audio, chat text, lamp or motor commands. A board reply confirms software state only. Always inspect both panels. The controller drops stale cues in its normal loop. This is not a separate power protection circuit.

## Development

The page is already built. To edit it, change app.js, expressions.js, Page.template or puppy.js. For an optional rebuild, keep the adjacent controller folder, use a C++17 compiler, put esbuild 0.25.10 on PATH and make three 0.180.0 available to the bundler. Run `python3 rebuild.py` in this folder. Keep index.html in place because it contains the nine voice clips. The renderer uses [Three.js](Three-LICENSE.txt).


The rebuild samples the controller’s [animation functions](../controller/src/conversation.h) every 50 ms. The browser uses those values for gaze, eyelids and pupil size on the illustrated dog. Physical panels render their own pixels. To rerun the browser tests use Node with jsdom 24 and run `node test.cjs` and `node link-test.cjs` in this folder. The [controller suite](../controller/rehearsal/run.py) covers the firmware logic separately.
