const previewTheme = new URLSearchParams(location.search).get('theme');
// getDay() counts from Sunday (0) in the visitor's local time zone.
const weeklyThemes = ['vinicius', 'henderson', 'rollins', 'coleman', 'coltrane', 'blakey', 'morgan'];
const theme = weeklyThemes.includes(previewTheme) ? previewTheme : weeklyThemes[new Date().getDay()];
const stylesheet = document.createElement('link');
stylesheet.rel = 'stylesheet';
stylesheet.href = 'css/' + theme + '.css';
stylesheet.setAttribute('blocking', 'render');
document.head.append(stylesheet);
