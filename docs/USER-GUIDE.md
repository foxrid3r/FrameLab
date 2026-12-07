# FrameLab user guide

## Open a video

Select **Open Video…** and choose a video. FrameLab creates a seek-friendly
proxy beside the source file. The progress panel reports when import is
complete, and editing controls remain unavailable while the proxy is built.

![FrameLab before a video is opened](screenshots/initial-window.png)

![Video import and proxy creation in progress](screenshots/video-import-progress.png)

## Navigate and mark a range

The header shows the video name. **Video Properties** shows the current frame
and time, total duration, and source frame rate. Use the timeline, frame-step
buttons, time-step buttons, or **Jump to frame** to select an exact frame.

Select **Set START (S)** and **Set STOP (E)** to mark a range. Both export tabs
can reuse the same range.

![A loaded video in the navigation workspace](screenshots/video-loaded.png)

Enable **Delete proxy on Browse or Close** if you do not want to retain the
generated proxy after switching videos or closing FrameLab.

## Measure a distance

1. Navigate to a frame with an object of known length and open **Measure**.
2. Select **Pick reference**, then click the two endpoints of the known span
   in the preview. FrameLab shows its length in pixels.
3. Enter the **Known distance**, select a **Unit** such as `mm` or `in`, and
   select **Apply scale**. FrameLab shows the resulting scale in units per pixel.
4. Select **Measure distance**, then click the two points you want to measure.
   FrameLab displays the distance in pixels and in your calibrated unit.

You can measure in pixels before setting a scale. Scroll to zoom, use the
middle mouse button to pan while placing points, and press **Esc** to cancel
point placement.

FrameLab keeps the latest distance on each measured frame while the video is
open. **Clear distance** removes the distance on the current frame.
The scale applies across the open video until you select **Reset scale** or
open a different video. For accurate physical distances, measure in the
same plane and at the same image scale as the reference. Recalibrate if the
camera view changes.

## Add flags

Open **Flags**, enter a description, and select **Add Flag (F)** to flag the
current frame. Press **F** when focus is outside a text field, or **Enter**
in the description field. Select a flag to jump to its frame. **Copy** copies
the table for pasting into Excel, and **Delete** removes selected flags.
Use **Import…** and **Export…** to load or save timestamp files.

![Flags controls with descriptions, timestamps, and frame numbers](screenshots/frame-flags-controls.png)

The flag table includes each flag's number, time, frame, description, and
frame rate. Copy it into Excel to review the marked events in a spreadsheet.

![Flag data in Excel with time, frame, description, and FPS columns](screenshots/exported-flags.png)

The bottom pane fits the selected tab, expanding for Flags and shrinking for
the other tabs. Drag the divider above the timeline to adjust its height;
each tab remembers your adjusted height until you close the app.

## Export a clip

Open **Clip Export**, select an output speed, review the generated filename,
and select **Export Clip**. A speed of `1.0` is normal speed; lower values
create slow-motion output. Exported clips use 30 FPS and contain no audio.

![Clip Export controls](screenshots/clip-export-controls.png)

## Export frame images

Open **Frame Images** and enter the first frame, last frame, and step interval.
Setting START or STOP automatically updates the corresponding image range field.
You can also edit the image range fields directly. Choose **Format**
for BMP (default), PNG, or JPG output. Enable **Save to
subfolder** to group the images, or **Monochrome** for grayscale
output. Set **Basename** to choose the filename prefix; it defaults to the video
filename without its extension whenever a video is opened. A blank basename
uses the video name. With **Save to subfolder** enabled, edit the adjacent
field to choose a subfolder name (default: `Frames`). These settings apply to
both **Export Images** and **Save Frame**.

![Frame Images controls](screenshots/frame-image-export-controls.png)

The toolbar's **Copy Frame** command places the current frame on the clipboard.
**Save Frame** writes it directly to disk. A green preview border and a
message in the progress panel confirm a successful save.

![Confirmation after saving the current frame](screenshots/saved-frame-feedback.png)

## Generated files

By default, FrameLab keeps its proxy beside the source video and can place
exported images in a `Frames` subfolder. Informational messages appear in the
progress panel without interrupting work.

![Source video, generated proxy, and Frames folder](screenshots/generated-proxy-and-frames-folder.png)

Exported filenames include the source name, zero-padded frame number, and
timestamp in milliseconds.

![Exported bitmap frame sequence](screenshots/exported-frame-images.png)

[Return to the project overview](../README.md)
