from kivy.animation import Animation
from kivy.utils import platform
from kivy.core.window import Window

try:
    from plyer import vibrator
except ImportError:
    vibrator = None

def add_interactive_behavior(widget):
    widget.is_hovered = False
    widget.is_animating = False
    widget.original_size = (70, 70)

    def on_touch(instance, touch):
        if instance.collide_point(*touch.pos) and not widget.is_animating:
            widget.is_animating = True

            base_w, base_h = (
                widget.original_size[0] + 10,
                widget.original_size[1] + 10
            ) if widget.is_hovered else widget.original_size

            shrink = (base_w - 5, base_h - 5)
            grow = (base_w, base_h)
            anim = Animation(size=shrink, duration=0.05) + Animation(size=grow, duration=0.08)
            anim.bind(on_complete=lambda *a: setattr(widget, 'is_animating', False))
            anim.start(widget)

            try:
                if platform in ('android', 'ios') and vibrator:
                    vibrator.vibrate(time=0.05)
            except:
                pass

    widget.bind(on_touch_down=on_touch)

    if platform in ('win', 'linux', 'macosx'):
        def on_hover(window, pos):
            if widget.collide_point(*pos):
                if not widget.is_hovered:
                    widget.is_hovered = True
                    Animation(size=(80, 80), duration=0.1).start(widget)
            else:
                if widget.is_hovered:
                    widget.is_hovered = False
                    Animation(size=(widget.original_size), duration=0.1).start(widget)
        Window.bind(mouse_pos=on_hover)
