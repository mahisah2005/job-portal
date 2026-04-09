# Course Video Setup Guide - Job Portal

## ✅ What Was Fixed

1. **Added Video Fields to Course Model** - `video` (file upload) and `video_url` (external video link)
2. **Updated Database** - Migration created and applied
3. **Fixed Video Player Template** - learning.html now properly displays videos
4. **Enhanced Admin Interface** - Easy video management in Django admin
5. **Fixed URL Configuration** - Removed broken imports

---

## 🎬 How to Add Videos to Courses

### Method 1: Upload Video File (Recommended for <500MB)

1. Go to **Django Admin** → **Courses** → **Courses**
2. Click on a course or create a new one
3. In the **Video Content** section, upload an MP4 file in the `video` field
4. Save the course
5. Video will be accessible as `/media/course_videos/your_video.mp4`

**Supported Formats:**
- `.mp4` (recommended)
- `.webm`
- `.ogg`
- `.mov`

**Video Requirements:**
- Maximum recommended size: 500MB
- Resolution: 720p or higher
- Codec: H.264 video, AAC audio

### Method 2: Use External Video URL

1. Go to **Django Admin** → **Courses** → **Courses**
2. Click on a course or create a new one
3. In the **Video Content** section, paste your video URL in the `video_url` field
4. Supported sources:
   - ✅ YouTube URLs
   - ✅ Vimeo URLs
   - ✅ Any video service with embed support

**Example URLs:**
- YouTube: `https://www.youtube.com/embed/VIDEO_ID`
- YouTube: `https://youtu.be/VIDEO_ID`
- YouTube: `https://www.youtube.com/watch?v=VIDEO_ID`
- Custom: `https://your-domain.com/videos/course.mp4`

---

## 🔧 Technical Details

### Settings Configuration (Already Done)

```python
# settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### URL Configuration (Already Done)

```python
# job_portal_project/urls.py
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### Database Schema

```python
# courses/models.py
class Course(models.Model):
    video = models.FileField(upload_to='course_videos/', blank=True, null=True)
    video_url = models.URLField(max_length=500, blank=True, null=True)
```

### Template Usage (Already Done)

The `learning.html` template automatically:
- Displays uploaded videos with HTML5 `<video>` tag
- Embeds external videos with `<iframe>`
- Shows fallback message if no video available

---

## 🐛 Debugging Video Issues

### Video Not Playing?

1. **Check if video exists:**
   - Click "Start Learning" for a purchased course
   - Open browser DevTools (F12)
   - Check Console for errors
   - Check Network tab for video file requests

2. **Verify video path:**
   ```python
   # In Django shell
   python manage.py shell
   >>> from courses.models import Course
   >>> c = Course.objects.first()
   >>> print(c.video.url)  # Should print /media/course_videos/filename.mp4
   ```

3. **Check file permissions:**
   - Ensure `media/course_videos/` folder exists
   - Run: `mkdir -p media/course_videos`

4. **Verify browser support:**
   - Test in Chrome, Firefox, Safari
   - Some older browsers don't support MP4

5. **Check MEDIA configuration:**
   - Open any page with a video
   - Right-click on video → "Inspect Element"
   - Verify `src` attribute shows correct URL

### For Uploaded Videos

```
Expected: /media/course_videos/myvideo.mp4
Actual: Check Network tab in DevTools
```

### For YouTube Videos

```
Expected: https://www.youtube.com/embed/VIDEO_ID
Format:  https://youtu.be/VIDEO_ID → Extract ID → /embed/ID
```

---

## 📋 Video Formats Comparison

| Method | Pros | Cons | Best For |
|--------|------|------|----------|
| **Uploaded MP4** | Full control, offline access | Storage space, bandwidth | Short courses, premium content |
| **YouTube** | Free hosting, CDN, analytics | Watermarks, ads in free tier | Long courses, embedded |
| **Vimeo** | Professional, no ads | Paid plans | High-quality courses |

---

## 🚀 Production Deployment Tips

### For AWS S3, Cloudinary, or CDN:

1. Install package: `pip install django-storages`

2. Configure settings.py:
   ```python
   STORAGES = {
       'default': {
           'BACKEND': 'storages.backends.s3boto3.S3Boto3Storage',
           'OPTIONS': {
               'AWS_STORAGE_BUCKET_NAME': 'your-bucket',
               'AWS_S3_REGION_NAME': 'us-east-1',
           }
       }
   }
   ```

3. Videos will automatically upload to your cloud storage

### For Large Files:

- Use resumable uploads library: `pip install django-chunked-upload`
- Implement video transcoding for multiple quality levels
- Use CDN for better performance

---

## ✨ Features Summary

| Feature | Status | Details |
|---------|--------|---------|
| Local Video Upload | ✅ Ready | MP4 files in `/media/course_videos/` |
| External Video URL | ✅ Ready | YouTube, Vimeo, custom URLs |
| HTML5 Video Player | ✅ Ready | With controls, fullscreen support |
| Fallback Message | ✅ Ready | Shows if no video available |
| Admin Interface | ✅ Ready | Easy drag-drop upload in Django admin |
| Access Control | ✅ Ready | Videos only for purchased courses |

---

## 🆘 Support

If videos still don't play:

1. Check `BASE_DIR` path in settings.py matches your project
2. Verify `MEDIA_ROOT = os.path.join(BASE_DIR, 'media')` exists
3. Ensure video file is valid MP4 (not corrupted)
4. Check browser console for specific errors
5. Try uploading different video format

---

**Last Updated:** April 2026
**Django Version:** 4.2+
