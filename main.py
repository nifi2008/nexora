from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty, BooleanProperty, ListProperty
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.core.clipboard import Clipboard
from kivy.metrics import dp
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.storage.jsonstore import JsonStore
from kivy.properties import StringProperty
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
import ast
import math
import re

KV = r'''
#:import dp kivy.metrics.dp
<CalcButton>:
    background_normal: ''
    background_down: ''
    color: app.fg
    font_size: '21sp'
    bold: True
    canvas.before:
        Color:
            rgba: app.button_color(self.role)
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(17)]
        Color:
            rgba: (1,1,1,0.055) if app.dark else (1,1,1,0.5)
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, dp(17))
            width: 0.7
    on_press:
        Animation.cancel_all(self, 'opacity')
        self.opacity = 0.72
    on_release:
        Animation(opacity=1, duration=.14, t='out_quad').start(self)

<RootUI>:
    orientation: 'vertical'
    padding: dp(18), dp(14), dp(18), dp(12)
    spacing: dp(12)
    canvas.before:
        Color:
            rgba: app.bg
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        size_hint_y: None
        height: dp(54)
        spacing: dp(10)
        Image:
            source: 'assets/nexora_logo.png'
            size_hint_x: None
            width: dp(43)
            allow_stretch: True
            keep_ratio: True
        BoxLayout:
            orientation: 'vertical'
            spacing: 0
            Label:
                text: 'NEXORA'
                color: app.fg
                bold: True
                font_size: '18sp'
                halign: 'left'
                valign: 'bottom'
                text_size: self.size
            Label:
                text: 'DIGITAL CALCULATOR'
                color: app.muted
                font_size: '9sp'
                halign: 'left'
                valign: 'top'
                text_size: self.size
        Widget:
        Button:
            text: '◷'
            size_hint_x: None
            width: dp(44)
            background_normal: ''
            background_color: app.panel
            color: app.fg
            font_size: '23sp'
            on_release: app.show_history()
        Button:
            text: '☼' if app.dark else '☾'
            size_hint_x: None
            width: dp(44)
            background_normal: ''
            background_color: app.panel
            color: app.accent
            font_size: '22sp'
            on_release: app.toggle_theme()
    BoxLayout:
        orientation: 'vertical'
        padding: dp(18), dp(14)
        spacing: dp(8)
        size_hint_y: .31
        canvas.before:
            Color:
                rgba: app.panel
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [dp(24)]
            Color:
                rgba: (0.0, 0.78, 1.0, 0.16) if app.dark else (0.0, 0.48, 0.75, 0.16)
            Line:
                rounded_rectangle: (self.x, self.y, self.width, self.height, dp(24))
                width: 1.05
        Label:
            text: root.expression if root.expression else 'Ready for your next calculation'
            color: app.muted
            font_size: '17sp'
            halign: 'right'
            valign: 'center'
            text_size: self.size
            shorten: True
            shorten_from: 'left'
        Widget:
        Label:
            text: root.result
            color: app.fg
            font_size: '42sp'
            bold: True
            halign: 'right'
            valign: 'center'
            text_size: self.size
            shorten: True
            shorten_from: 'left'
        BoxLayout:
            size_hint_y: None
            height: dp(28)
            Widget:
            Button:
                text: 'COPY RESULT'
                size_hint_x: None
                width: dp(112)
                font_size: '10sp'
                bold: True
                color: app.accent
                background_normal: ''
                background_color: (0,0,0,0)
                on_release: app.copy_result()
    GridLayout:
        cols: 4
        spacing: dp(9)
        size_hint_y: .69
        row_default_height: dp(60)
        row_force_default: True
        CalcButton:
            text: 'AC'
            on_release: app.clear_all()
            role: 'utility'
        CalcButton:
            text: '( )'
            on_release: app.add_parenthesis()
            role: 'utility'
        CalcButton:
            text: '%'
            on_release: app.percent()
            role: 'utility'
        CalcButton:
            text: '⌫'
            on_release: app.backspace()
            role: 'utility'
        CalcButton:
            text: '7'
            on_release: app.append('7')
        CalcButton:
            text: '8'
            on_release: app.append('8')
        CalcButton:
            text: '9'
            on_release: app.append('9')
        CalcButton:
            text: '÷'
            on_release: app.append('÷')
            role: 'operator'
        CalcButton:
            text: '4'
            on_release: app.append('4')
        CalcButton:
            text: '5'
            on_release: app.append('5')
        CalcButton:
            text: '6'
            on_release: app.append('6')
        CalcButton:
            text: '×'
            on_release: app.append('×')
            role: 'operator'
        CalcButton:
            text: '1'
            on_release: app.append('1')
        CalcButton:
            text: '2'
            on_release: app.append('2')
        CalcButton:
            text: '3'
            on_release: app.append('3')
        CalcButton:
            text: '−'
            on_release: app.append('−')
            role: 'operator'
        CalcButton:
            text: '±'
            on_release: app.toggle_sign()
            role: 'utility'
        CalcButton:
            text: '0'
            on_release: app.append('0')
        CalcButton:
            text: '.'
            on_release: app.append('.')
        CalcButton:
            text: '+'
            on_release: app.append('+')
            role: 'operator'
        CalcButton:
            text: 'x²'
            on_release: app.square()
            role: 'utility'
        CalcButton:
            text: '√'
            on_release: app.sqrt()
            role: 'utility'
        CalcButton:
            text: 'ANS'
            on_release: app.answer()
            role: 'utility'
        CalcButton:
            text: '='
            on_release: app.calculate()
            role: 'equals'
'''

class SafeEvaluator(ast.NodeVisitor):
    def visit_Expression(self, node): return self.visit(node.body)
    def visit_Constant(self, node):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool): return node.value
        raise ValueError('Invalid value')
    def visit_UnaryOp(self, node):
        value = self.visit(node.operand)
        if isinstance(node.op, ast.UAdd): return value
        if isinstance(node.op, ast.USub): return -value
        raise ValueError('Invalid operator')
    def visit_BinOp(self, node):
        a, b = self.visit(node.left), self.visit(node.right)
        if isinstance(node.op, ast.Add): out = a + b
        elif isinstance(node.op, ast.Sub): out = a - b
        elif isinstance(node.op, ast.Mult): out = a * b
        elif isinstance(node.op, ast.Div):
            if b == 0: raise ZeroDivisionError
            out = a / b
        elif isinstance(node.op, ast.Pow):
            if abs(b) > 100 or abs(a) > 1e100: raise ValueError('Limit exceeded')
            out = a ** b
        else: raise ValueError('Invalid operator')
        if isinstance(out, complex) or not math.isfinite(float(out)) or abs(out) > 1e100:
            raise ValueError('Result out of range')
        return out
    def generic_visit(self, node): raise ValueError('Invalid expression')

def evaluate(expression):
    expression = expression.replace('×', '*').replace('÷', '/').replace('−', '-')
    if not expression or not re.fullmatch(r'[0-9+\-*/(). eE]+', expression):
        raise ValueError('Invalid expression')
    tree = ast.parse(expression, mode='eval')
    return SafeEvaluator().visit(tree)

class CalcButton(Button):
    role = StringProperty('number')

class RootUI(BoxLayout):
    expression = StringProperty('')
    result = StringProperty('0')

class NexoraApp(App):
    dark = BooleanProperty(True)
    bg = ListProperty([0.025, 0.04, 0.075, 1])
    panel = ListProperty([0.055, 0.085, 0.14, 1])
    fg = ListProperty([0.92, 0.96, 1, 1])
    muted = ListProperty([0.48, 0.58, 0.7, 1])
    accent = ListProperty([0.0, 0.78, 1.0, 1])
    history = []
    last_answer = '0'

    def build(self):
        self.title = 'NEXORA Calculator'
        self.icon = 'assets/nexora_logo.png'
        self.settings = JsonStore('nexora_settings.json')
        self.dark = self.settings.get('appearance').get('dark', True) if self.settings.exists('appearance') else True
        self.root_ui = Builder.load_string(KV)
        self.apply_theme()
        return self.root_ui

    def button_color(self, role):
        if role == 'operator': return [0.02, 0.30, 0.43, 1] if self.dark else [0.78, 0.91, 0.97, 1]
        if role == 'equals': return [0.0, 0.62, 0.86, 1]
        if role == 'utility': return [0.10, 0.16, 0.24, 1] if self.dark else [0.88, 0.92, 0.96, 1]
        return [0.07, 0.105, 0.16, 1] if self.dark else [0.96, 0.975, 0.99, 1]

    def apply_theme(self):
        if self.dark:
            self.bg = [0.025, 0.04, 0.075, 1]; self.panel = [0.055, 0.085, 0.14, 1]
            self.fg = [0.92, 0.96, 1, 1]; self.muted = [0.48, 0.58, 0.7, 1]
        else:
            self.bg = [0.93, 0.955, 0.98, 1]; self.panel = [1, 1, 1, 1]
            self.fg = [0.075, 0.12, 0.19, 1]; self.muted = [0.40, 0.48, 0.57, 1]

    def toggle_theme(self):
        self.dark = not self.dark
        self.settings.put('appearance', dark=self.dark)
        self.apply_theme()

    def append(self, value):
        if self.root_ui.result in ('Error', 'Cannot divide by zero') and not self.root_ui.expression:
            self.root_ui.result = '0'
        if value in '+−×÷' and not self.root_ui.expression and value != '−': return
        self.root_ui.expression += value
        self.preview()

    def preview(self):
        expr = self.root_ui.expression
        if not expr: self.root_ui.result = '0'; return
        if expr[-1] in '+−×÷.(': return
        try: self.root_ui.result = self.format_number(evaluate(expr))
        except Exception: pass

    def format_number(self, number):
        if abs(number) < 1e-12: number = 0
        if float(number).is_integer(): return f'{int(number):,}'
        return f'{number:,.10f}'.rstrip('0').rstrip('.')

    def clear_all(self): self.root_ui.expression = ''; self.root_ui.result = '0'
    def backspace(self):
        self.root_ui.expression = self.root_ui.expression[:-1]
        self.preview()

    def calculate(self):
        expr = self.root_ui.expression
        if not expr: return
        try:
            value = evaluate(expr)
            formatted = self.format_number(value)
            self.history.insert(0, (expr, formatted)); self.history = self.history[:50]
            self.last_answer = str(value)
            self.root_ui.expression = ''
            self.root_ui.result = formatted
        except ZeroDivisionError:
            self.root_ui.result = 'Cannot divide by zero'
        except Exception:
            self.root_ui.result = 'Error'

    def add_parenthesis(self):
        expr = self.root_ui.expression
        if expr.count('(') > expr.count(')') and expr and (expr[-1].isdigit() or expr[-1] == ')'):
            self.append(')')
        elif not expr or expr[-1] in '+−×÷(':
            self.append('(')
        elif expr[-1].isdigit() or expr[-1] == ')':
            self.append('×(')
        else: self.append('(')

    def percent(self):
        expr = self.root_ui.expression
        match = re.search(r'(\d+(?:\.\d*)?|\.\d+)$', expr)
        if match:
            start, end = match.span()
            self.root_ui.expression = expr[:start] + '(' + match.group() + '/100)'
            self.preview()

    def toggle_sign(self):
        expr = self.root_ui.expression
        match = re.search(r'(\d+(?:\.\d*)?|\.\d+)$', expr)
        if match:
            start, end = match.span(); number = match.group()
            if start > 0 and expr[start-1] == '-' and (start == 1 or expr[start-2] in '+−×÷('):
                self.root_ui.expression = expr[:start-1] + number
            else: self.root_ui.expression = expr[:start] + '(-' + number + ')'
            self.preview()
        elif not expr: self.root_ui.expression = '−'

    def square(self):
        if self.root_ui.expression:
            self.root_ui.expression = '(' + self.root_ui.expression + ')**2'; self.preview()

    def sqrt(self):
        if self.root_ui.expression:
            try:
                value = evaluate(self.root_ui.expression)
                if value < 0: raise ValueError()
                self.root_ui.expression = str(math.sqrt(value)); self.preview()
            except Exception: self.root_ui.result = 'Error'

    def answer(self): self.append(self.last_answer)

    def copy_result(self):
        if self.root_ui.result not in ('0', 'Error', 'Cannot divide by zero'):
            Clipboard.copy(self.root_ui.result)

    def show_history(self):
        content = BoxLayout(orientation='vertical', padding=dp(14), spacing=dp(10))
        content.add_widget(Label(text='RECENT CALCULATIONS', size_hint_y=None, height=dp(35), color=self.fg, bold=True))
        scroll = ScrollView()
        rows = GridLayout(cols=1, spacing=dp(8), size_hint_y=None)
        rows.bind(minimum_height=rows.setter('height'))
        if not self.history:
            rows.add_widget(Label(text='No calculations yet', size_hint_y=None, height=dp(50), color=self.muted))
        for expr, result in self.history:
            btn = Button(text=f'{expr}\n= {result}', size_hint_y=None, height=dp(62), background_normal='', background_color=self.button_color('utility'), color=self.fg, halign='right')
            btn.bind(on_release=lambda b, e=expr: self.restore_expression(e))
            rows.add_widget(btn)
        scroll.add_widget(rows); content.add_widget(scroll)
        clear = Button(text='CLEAR HISTORY', size_hint_y=None, height=dp(46), background_normal='', background_color=self.button_color('operator'), color=self.fg)
        popup = Popup(title='History', content=content, size_hint=(.9, .75), separator_color=self.accent, background_color=self.panel)
        clear.bind(on_release=lambda *_: (self.history.clear(), popup.dismiss()))
        content.add_widget(clear); popup.open()

    def restore_expression(self, expr):
        self.root_ui.expression = expr; self.preview()

if __name__ == '__main__':
    NexoraApp().run()
