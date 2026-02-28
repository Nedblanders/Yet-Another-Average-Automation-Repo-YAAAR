import secrets
from pathlib import Path

from flask import (
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from flask_login import current_user
from PIL import Image, ImageSequence, UnidentifiedImageError

from yaar.extensions import db
from yaar.forms import ProfileForm
from yaar.routes import bp

DEFAULT_MAX_PROFILE_IMAGE_BYTES = 2 * 1024 * 1024
DEFAULT_ALLOWED_IMAGE_FORMATS = {"JPEG": "jpg", "PNG": "png", "GIF": "gif"}


def _get_upload_size(uploaded):
    size = getattr(uploaded, "content_length", None)
    if size:
        return size
    stream = getattr(uploaded, "stream", None)
    if stream is None:
        return None
    try:
        stream.seek(0, 2)
        size = stream.tell()
        stream.seek(0)
        return size
    except Exception:
        try:
            stream.seek(0)
        except Exception:
            pass
        return None


def _crop_square(img):
    width, height = img.size
    side = min(width, height)
    left = (width - side) // 2
    top = (height - side) // 2
    return img.crop((left, top, left + side, top + side))


def _process_profile_image(uploaded, profile_dir, user_id):
    max_bytes = current_app.config.get(
        "PROFILE_MAX_IMAGE_BYTES", DEFAULT_MAX_PROFILE_IMAGE_BYTES
    )
    allowed_formats = current_app.config.get(
        "PROFILE_ALLOWED_IMAGE_FORMATS", DEFAULT_ALLOWED_IMAGE_FORMATS
    )
    size = _get_upload_size(uploaded)
    if size and size > max_bytes:
        max_mb = max_bytes / (1024 * 1024)
        return None, f"Profile picture must be smaller than {max_mb:g} MB."
    stream = getattr(uploaded, "stream", None)
    if stream is None:
        return None, "Profile picture upload failed."
    try:
        stream.seek(0)
        with Image.open(stream) as img:
            img.verify()
    except (UnidentifiedImageError, OSError):
        return None, "Profile picture must be a valid image or GIF."
    finally:
        try:
            stream.seek(0)
        except Exception:
            pass

    try:
        with Image.open(stream) as img:
            image_format = img.format
            if image_format not in allowed_formats:
                return None, "Profile picture must be a PNG, JPG, or GIF."

            ext = allowed_formats[image_format]
            unique_name = f"user_{user_id}_{secrets.token_urlsafe(8)}.{ext}"
            destination = profile_dir / unique_name

            if image_format == "GIF" and getattr(img, "is_animated", False):
                frames = []
                durations = []
                loop = img.info.get("loop", 0)
                for frame in ImageSequence.Iterator(img):
                    frame = frame.convert("RGBA")
                    frame = _crop_square(frame)
                    frames.append(frame)
                    durations.append(frame.info.get("duration", img.info.get("duration", 40)))
                if not frames:
                    return None, "Profile picture must be a valid GIF."
                frames[0].save(
                    destination,
                    format="GIF",
                    save_all=True,
                    append_images=frames[1:],
                    duration=durations,
                    loop=loop,
                    disposal=2,
                )
            else:
                if image_format == "GIF":
                    img = img.convert("RGBA")
                elif image_format == "JPEG":
                    img = img.convert("RGB")
                cropped = _crop_square(img)
                cropped.save(destination, format=image_format)
    except (UnidentifiedImageError, OSError, ValueError):
        return None, "Profile picture could not be processed."

    return unique_name, None


@bp.route("/profile", methods=["GET", "POST"])
def profile():
    """User profile management page."""
    form = ProfileForm()

    if request.method == "GET":
        form.first_name.data = current_user.first_name or ""
        form.last_name.data = current_user.last_name or ""
        form.team.data = current_user.team or ""

    if form.validate_on_submit():
        current_user.first_name = (form.first_name.data or "").strip() or None
        current_user.last_name = (form.last_name.data or "").strip() or None
        current_user.team = (form.team.data or "").strip() or None

        password_change = any(
            [
                form.current_password.data,
                form.new_password.data,
                form.confirm_password.data,
            ]
        )

        if password_change:
            if not all(
                [
                    form.current_password.data,
                    form.new_password.data,
                    form.confirm_password.data,
                ]
            ):
                flash("Fill out all password fields to change your password.", "warning")
                return render_template("profile.html", form=form)
            if not current_user.check_password(form.current_password.data):
                flash("Current password is incorrect.", "danger")
                return render_template("profile.html", form=form)
            current_user.set_password(form.new_password.data)

        uploaded = form.profile_image.data
        if uploaded and uploaded.filename:
            profile_dir = Path(current_app.static_folder) / "IMG" / "profiles"
            profile_dir.mkdir(parents=True, exist_ok=True)

            saved_name, error = _process_profile_image(
                uploaded, profile_dir, current_user.id
            )
            if error:
                flash(error, "warning")
                return render_template("profile.html", form=form)

            current_user.profile_image = f"IMG/profiles/{saved_name}"

        db.session.commit()
        flash("Profile updated.", "success")
        return redirect(url_for("main.profile"))

    return render_template("profile.html", form=form)
