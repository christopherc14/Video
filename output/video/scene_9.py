from manim import *

class Scene9(Scene):
    def construct(self):
        # Create the array
        array = [Rectangle(width=0.8, height=0.8, color=WHITE, fill_opacity=0.3) for _ in range(8)]
        array_numbers = [Text(str(i), font_size=24) for i in [1, 2, 3, 4, 5, 6, 7, 8]]
        
        # Position the array elements
        for i, (rect, num) in enumerate(zip(array, array_numbers)):
            rect.move_to(LEFT * 3 + RIGHT * i * 0.9)
            num.move_to(rect.get_center())
        
        array_group = VGroup(*array, *array_numbers)
        array_group.move_to(UP * 1.5)
        
        # Create pointers
        left_pointer = Arrow(start=UP * 0.5, end=DOWN * 0.5, color=RED)
        right_pointer = Arrow(start=UP * 0.5, end=DOWN * 0.5, color=BLUE)
        mid_pointer = Arrow(start=UP * 0.5, end=DOWN * 0.5, color=GREEN)
        
        left_text = Text("L", font_size=20, color=RED).next_to(left_pointer, DOWN)
        right_text = Text("R", font_size=20, color=BLUE).next_to(right_pointer, DOWN)
        mid_text = Text("M", font_size=20, color=GREEN).next_to(mid_pointer, DOWN)
        
        # Position initial pointers
        left_pointer.next_to(array[0], UP)
        left_text.next_to(left_pointer, UP)
        right_pointer.next_to(array[7], UP)
        right_text.next_to(right_pointer, UP)
        mid_pointer.next_to(array[3], UP)
        mid_text.next_to(mid_pointer, UP)
        
        # Show array and initial setup
        self.play(Create(array_group), run_time=1)
        self.play(
            Create(left_pointer), Write(left_text),
            Create(right_pointer), Write(right_text),
            Create(mid_pointer), Write(mid_text),
            run_time=1
        )
        self.wait(0.5)
        
        # Step 1: Mid = 4, target = 4, found!
        step1_text = Text("Step 1: Found 4!", font_size=24, color=GREEN).move_to(DOWN * 0.5)
        array[3].set_fill(GREEN, opacity=0.5)
        self.play(Write(step1_text), run_time=0.8)
        self.wait(0.5)
        
        # Quick montage - show the search process rapidly
        montage_text = Text("Binary Search Montage", font_size=20, color=YELLOW).move_to(DOWN * 1.5)
        self.play(Write(montage_text), run_time=0.5)
        
        # Quick pointer movements to show the process
        self.play(
            mid_pointer.animate.next_to(array[1], UP),
            mid_text.animate.next_to(array[1], UP, buff=0.3),
            run_time=0.3
        )
        self.play(
            mid_pointer.animate.next_to(array[5], UP),
            mid_text.animate.next_to(array[5], UP, buff=0.3),
            run_time=0.3
        )
        self.play(
            mid_pointer.animate.next_to(array[3], UP),
            mid_text.animate.next_to(array[3], UP, buff=0.3),
            run_time=0.3
        )
        
        # Clear montage elements
        self.play(
            FadeOut(left_pointer), FadeOut(left_text),
            FadeOut(right_pointer), FadeOut(right_text),
            FadeOut(mid_pointer), FadeOut(mid_text),
            FadeOut(step1_text), FadeOut(montage_text),
            run_time=0.5
        )
        
        # Create O(log n) text
        efficiency_text = Text("O(log n) efficiency!", font_size=36, color=GREEN)
        efficiency_text.move_to(DOWN * 0.5)
        
        # Create thumbs up icon using simple shapes
        thumb_circle = Circle(radius=0.3, color=YELLOW, fill_opacity=1)
        thumb_rect = Rectangle(width=0.2, height=0.4, color=YELLOW, fill_opacity=1)
        thumb_rect.move_to(thumb_circle.get_center() + DOWN * 0.35)
        thumbs_up = VGroup(thumb_circle, thumb_rect)
        thumbs_up.move_to(RIGHT * 3)
        
        # Add a simple smile to the thumbs up
        smile = Arc(radius=0.15, start_angle=PI, angle=PI, color=BLACK, stroke_width=3)
        smile.move_to(thumb_circle.get_center() + DOWN * 0.05)
        thumbs_up.add(smile)
        
        # Show final message
        self.play(Write(efficiency_text), run_time=1.5)
        self.play(Create(thumbs_up), run_time=1)
        
        # Final highlight of the found element
        self.play(array[3].animate.set_fill(GREEN, opacity=0.8), run_time=0.5)
        
        self.wait(2)