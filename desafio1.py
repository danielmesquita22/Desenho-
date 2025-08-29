

import random
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle, Ellipse
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button

from kivy.uix.slider import Slider
from kivy.uix.spinner import Spinner




class MyPaintWidget(Widget):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		self.line_width = 2
		self.shape = 'Linha'

	def set_shape(self, instance, value):
		self.shape = value

	def on_touch_down(self, touch):
		r = random.random()
		g = random.random()
		b = random.random()
		with self.canvas:
			Color(r, g, b)
			if self.shape == 'Linha':
				touch.ud['line'] = Line(points=(touch.x, touch.y), width=self.line_width)
			elif self.shape == 'Retângulo':
				touch.ud['start'] = (touch.x, touch.y)
				touch.ud['rect'] = Rectangle(pos=(touch.x, touch.y), size=(1, 1))
			elif self.shape == 'Elipse':
				touch.ud['start'] = (touch.x, touch.y)
				touch.ud['ellipse'] = Ellipse(pos=(touch.x, touch.y), size=(1, 1))

	def on_touch_move(self, touch):
		if self.shape == 'Linha' and 'line' in touch.ud:
			touch.ud['line'].points += [touch.x, touch.y]
		elif self.shape == 'Retângulo' and 'rect' in touch.ud and 'start' in touch.ud:
			x0, y0 = touch.ud['start']
			x1, y1 = touch.x, touch.y
			pos = (min(x0, x1), min(y0, y1))
			size = (abs(x1 - x0), abs(y1 - y0))
			touch.ud['rect'].pos = pos
			touch.ud['rect'].size = size
		elif self.shape == 'Elipse' and 'ellipse' in touch.ud and 'start' in touch.ud:
			x0, y0 = touch.ud['start']
			x1, y1 = touch.x, touch.y
			pos = (min(x0, x1), min(y0, y1))
			size = (abs(x1 - x0), abs(y1 - y0))
			touch.ud['ellipse'].pos = pos
			touch.ud['ellipse'].size = size

	def clear_canvas(self, instance):
		self.canvas.clear()

	def set_line_width(self, instance, value):
		self.line_width = value




class MyPaintApp(App):
	def build(self):
		layout = FloatLayout()
		paint_widget = MyPaintWidget()
		layout.add_widget(paint_widget)

		btn = Button(text='Limpar',
					 size_hint=(0.15, 0.08),
					 pos_hint={'x': 0.8, 'top': 1})
		btn.bind(on_release=paint_widget.clear_canvas)
		layout.add_widget(btn)

		slider = Slider(min=1, max=10, value=2,
						size_hint=(0.5, 0.08),
						pos_hint={'x': 0.25, 'top': 1})
		slider.bind(value=paint_widget.set_line_width)
		layout.add_widget(slider)

		spinner = Spinner(
			text='Linha',
			values=('Linha', 'Retângulo', 'Elipse'),
			size_hint=(0.15, 0.08),
			pos_hint={'x': 0.0, 'top': 1}
		)
		spinner.bind(text=paint_widget.set_shape)
		layout.add_widget(spinner)

		return layout

if __name__ == '__main__':
	MyPaintApp().run()

