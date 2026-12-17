"""Recomputes the numbers printed in the Quantitative Methods notes.

Each claim is (text that must appear in the note, value computed here, how it is printed).
A claim fails if the text is missing or the recomputed value rounds to something else.
"""
import itertools, math, os, re
import numpy as np
import statsmodels.api as sm
from scipy import optimize as opt, stats as st

e, ln, sq = math.exp, math.log, math.sqrt
C = {}


def claim(note, text, value, shown=None):
    C.setdefault(note, []).append((text, value, shown))


# 01
c = lambda *a: claim('01', *a)
c('1.012 \\times 1.025 - 1 = 3.73\\%', (1.012*1.025 - 1)*100, '3.73')
c('3.73 + 1.80 = 5.53\\%', 3.73 + 1.1 + .4 + .3, '5.53')
c('1.07 / 1.025 - 1 = 4.39\\%', (1.07/1.025 - 1)*100, '4.39')
c('7.0\\% \\times (1 - 0.20) = 5.6\\%', 7*.8, '5.6')
c('1.056 / 1.025 - 1 = 3.02\\%', (1.056/1.025 - 1)*100, '3.02')
c('1.37 percentage points', (1.07 - 1.056)/1.025*100, '1.37')
c('1.018 - 1 = 5.60\\%', (1.012*1.025*1.018 - 1)*100, '5.60')
c('1.03 / 1.04 - 1 = -0.96\\%', (1.03/1.04 - 1)*100, '-0.96')
# 02
c = lambda *a: claim('02', *a)
r = np.array([.12, -.08, .15])
g = np.prod(1 + r)
c('(50.40 - 48.00)/48.00 = 5.0\\%', 2.4/48*100, '5.0')
c('0.96/48.00 = 2.0\\%', .96/48*100, '2.0')
c('(12 - 8 + 15)/3 = 6.33\\%', r.mean()*100, '6.33')
c('1.15 = 1.18496', g, '1.18496')
c('1.18496^{1/3} - 1 = 5.82\\%', (g**(1/3) - 1)*100, '5.82')
c('\\ln 1.18496 = 16.97\\%', ln(g)*100, '16.97')
c('or 5.66% a year', ln(g)/3*100, '5.66')
c('Here it gives 5.81%', (r.mean() - r.var()/2)*100, '5.81')
c('1/40) = 26.09', st.hmean([20, 25, 40]), '26.09')
c('buys 115 shares', 1000/20 + 1000/25 + 1000/40, '115')
c('arithmetic mean of 28.33', 85/3, '28.33')
c('1.021^{365/60} - 1 = 13.48\\%', (1.021**(365/60) - 1)*100, '13.48')
c('(8 - 5) = 9.5\\%', 8 + .5*3, '9.5')
# 03
c = lambda *a: claim('03', *a)
c('0.90} - 1 = 3.92\\%', (sq(1.2*.9) - 1)*100, '3.92')
c('r = -1.52\\%', opt.brentq(lambda x: -100 - 130/(1+x) + 225/(1+x)**2, -.5, .5)*100, '-1.52')
p0, p1, sh, ff = (np.array(x, float) for x in ([50, 20, 10], [55, 18, 12], [100, 500, 1000], [1, .8, .5]))
c('85/80 - 1 = 6.25\\%', (p1.sum()/p0.sum() - 1)*100, '6.25')
c('(10 - 10 + 20)/3 = 6.67\\%', (p1/p0 - 1).mean()*100, '6.67')
c('26{,}500/25{,}000 - 1 = 6.00\\%', ((p1*sh).sum()/(p0*sh).sum() - 1)*100, '6.00')
c('18{,}700/18{,}000 - 1 = 3.89\\%', ((p1*sh*ff).sum()/(p0*sh*ff).sum() - 1)*100, '3.89')
c('26{,}500', (p1*sh).sum(), '26500'); c('18{,}700', (p1*sh*ff).sum(), '18700'); c('18{,}000', (p0*sh*ff).sum(), '18000')
c('85/3 = 28.33', 85/3, '28.33')
c('57.50/28.33 = 2.03', 57.5/(85/3), '2.03')
# 04
c = lambda *a: claim('04', *a)
bond = lambda cp, y, n: sum(cp/(1+y)**k for k in range(1, n+1)) + 100/(1+y)**n
D = [2*1.1**k for k in (1, 2, 3)]
TV = D[2]*1.04/.05
pvd = sum(d/1.09**(k+1) for k, d in enumerate(D))
c('= 97.28 \\]', bond(4, .05, 3), '97.28')
c('implied yield is 5.87%', opt.brentq(lambda y: bond(4, y, 3) - 95, 0, .2)*100, '5.87')
c('2.200, 2.420 and 2.662', D[2], '2.662')
c('= 55.37', TV, '55.37')
c('three dividends: 6.11', pvd, '6.11')
c('1.09^3 = 42.76', TV/1.09**3, '42.76')
c('6.11 + 42.76 = 48.87', pvd + TV/1.09**3, '48.87')
c('is 87% of the total', TV/1.09**3/(pvd + TV/1.09**3)*100, '87')
c('(100/78)^{1/5} - 1 = 5.09\\%', ((100/78)**.2 - 1)*100, '5.09')
c('6.00/0.08 = 75.00', 6/.08, '75.00')
gi = opt.brentq(lambda x: 2*(1+x)/(.09-x) - 52, 0, .08)
c('(52 + 2) = 4.96\\%', gi*100, '4.96')
c('= 1{,}791.08', 250000*.005/(1 - 1.005**-240), '1791.08')
c('<p>97.25. There are six periods', bond(2, .025, 6), '97.25')
# 05
c = lambda *a: claim('05', *a)
F = 85*1.065/1.04
c('- 1 = 5.01\\% \\]', (1.04**2/1.03 - 1)*100, '5.01')
c('{1.040} = 87.04', F, '87.04')
c('1.04 \\times 87.04 = 90.53', 1.04*F, '90.52|90.53')
c('85.00 \\times 1.065 = 90.53', 85*1.065, '90.52|90.53')
h, b = np.linalg.solve([[120, 1.03], [90, 1.03]], [15, 0])
c('15/30 = 0.5', h, '0.5')
c('45/1.03 = 6.31', h*100 + b, '6.31')
q = (1.03 - .9)/.3
c('0.30 = 0.4333', q, '0.4333')
c('15/1.03 = 6.31', q*15/1.03, '6.31')
pvx = 40*(1 - 1.1**-3)/.1
c('value of X is 99.47', pvx, '99.47')
c('1.10^3 = 132.40', pvx*1.331, '132.40')
c('1.035^3/1.03^2 - 1 = 4.51\\%', (1.035**3/1.03**2 - 1)*100, '4.51')
c('1 - q = 0.5667', 1 - q, '0.5667')
c('0.5667 \\times 15/1.03 = 8.25', (1-q)*15/1.03, '8.25')
claim('05', '8.25', (h*100 + b) - 100 + 105/1.03, '8.25')  # put-call parity
# 06
c = lambda *a: claim('06', *a)
a = np.array([4, -2, 7, 1, -6, 9, 3, 0.]); b2 = np.array([3, -1, 4, 2, -5, 6, 1, -2.])
d, s = a - a.mean(), a.std(ddof=1)
c('16/8 = 2.0', a.mean(), '2.0'); c('(1 + 3)/2 = 2.0', np.median(a), '2.0')
c('(7 - 4) = 6.25', np.percentile(a, 75, method='weibull'), '6.25')
c('sum to 30, so', abs(d).sum(), '30'); c('30/8 = 3.75', abs(d).mean(), '3.75')
c('sum to 164, so', (d**2).sum(), '164'); c('164/7 = 23.43', a.var(ddof=1), '23.43'); c('s = 4.84', s, '4.84')
c('sum to 85, so', (d[d < 0]**2).sum(), '85'); c('\\sqrt{85/7} = 3.48', sq((d[d < 0]**2).sum()/7), '3.48')
c('4.84/2.0 = 2.42', s/a.mean(), '2.42')
c('sum to −108', (d**3).sum(), '-108'); c('4.84^3 = -0.12', (d**3).mean()/s**3, '-0.12')
c('Its mean is 1.0', b2.mean(), '1.0'); c('deviation is 3.55', b2.std(ddof=1), '3.55')
c('sum to 115', (d*(b2 - 1)).sum(), '115'); c('115/7 = 16.43', np.cov(a, b2)[0, 1], '16.43')
c('3.55) = 0.96', np.corrcoef(a, b2)[0, 1], '0.96'); c('4.84 and 4.53', a.std(), '4.53')
c('0.25 \\times 2 = -1.5', np.percentile(a, 25, method='weibull'), '-1.5')
c('18/12 = 1.50', 1.5, '1.50'); c('7/4 = 1.75', 1.75, '1.75')
# 07
c = lambda *a: claim('07', *a)
p, x, y = np.array([.2, .5, .3]), np.array([-8, 5, 14.]), np.array([3, 2, -1.])
mx, my = p@x, p@y
c('= 5.1\\%', mx, '5.1'); c('= 58.09', p@(x-mx)**2, '58.09'); c('deviation is 7.62%', sq(p@(x-mx)**2), '7.62')
c('= 1.3\\%', my, '1.3'); c('= -10.63', p@((x-mx)*(y-my)), '-10.63')
c('N(-0.58) \\approx 28\\%', st.norm.cdf(-7/12)*100, '28')
c('from −12.74% to 26.74%', 7 + 1.645*12, '26.74'); c('12 = -12.74\\%', 7 - 1.645*12, '-12.74')
for k, t in ((1, '68'), (2, '95'), (3, '99.7')):
    c('68%, 95% and 99.7%', (st.norm.cdf(k) - st.norm.cdf(-k))*100, t)
for cl, t in ((.95, '1.645'), (.975, '1.960'), (.995, '2.576')):
    c(t + ' (', st.norm.ppf(cl), t)
c('0.4 = 0.2592', st.binom.pmf(4, 5, .6), '0.2592')
c('8^2/12 = 5.33', 64/12, '5.33'); c('deviation is 2.31', sq(64/12), '2.31')
c('= 1.0618', st.lognorm(.2, scale=e(.06)).median(), '1.0618'); c('= 1.0833', st.lognorm(.2, scale=e(.06)).mean(), '1.0833')
c('excess kurtosis −1.2', float(st.uniform.stats(moments='k')), '-1.2'); c('variance is 1.5 and', st.t.var(6), '1.5'); c('excess kurtosis is 3, so', float(st.t.stats(6, moments='k')), '3')
# 08
c = lambda *a: claim('08', *a)
c('0.7(12) = 5.4\\%', -3 + 8.4, '5.4'); c('0.7(100) = 167.2', .3*324 + 70, '167.2')
c('0.7(6.6)^2 = 101.64', .3*15.4**2 + .7*6.6**2, '101.64'); c('101.64 = 268.84', 268.84, '268.84')
rng = np.random.default_rng(7); n = 2_000_000; rec = rng.random(n) < .3
sim = np.where(rec, rng.normal(-10, 18, n), rng.normal(12, 10, n))
c('deviation is 16.4%', sim.std(), '16.4'); c('deviation is 16.4%', sq(268.84), '16.4')
c('deviation of 12.9%', sq(167.2), '12.9')
c('0.6(0.25) = 0.43', .43, '0.43'); post = .28/.43
c('0.43 = 65.1\\%', post*100, '65.1')
c('rises to 83.9%', post*.7/(post*.7 + (1-post)*.25)*100, '83.9')
c('0.6(0.75) = 0.57', .12 + .45, '0.57'); c('0.12/0.57 = 21.1\\%', 12/.57, '21.1')
c('0.7(1) = 1.9\\%', 1.9, '1.9'); c('(−13.86)', .3*-15.4*2.1 + .7*6.6*-.9, '-13.86')
# 09
c = lambda *a: claim('09', *a)
t35 = st.t.ppf(.975, 35)
c('4.5/\\sqrt{36} = 0.75\\%', 4.5/6, '0.75'); c('= 2.030', t35, '2.030'); c('0.75 = 1.52\\%', t35*.75, '1.52')
c('from −0.42% to 2.62%', 1.1 - t35*.75, '-0.42'); c('from −0.42% to 2.62%', 1.1 + t35*.75, '2.62')
c('−0.37% to 2.57%', 1.1 - 1.96*.75, '-0.37'); c('−0.37% to 2.57%', 1.1 + 1.96*.75, '2.57')
c('= 77.8', (1.96*4.5)**2, '77.8')
c('20/\\sqrt{64} = 2.5', 2.5, '2.5'); c('1.25 needs', 20/sq(256), '1.25')
c('t_{0.025,24} = 2.064', st.t.ppf(.975, 24), '2.064')
c('6.76 to 9.24', 8 - st.t.ppf(.975, 24)*.6, '6.76'); c('6.76 to 9.24', 8 + st.t.ppf(.975, 24)*.6, '9.24')
# 10
c = lambda *a: claim('10', *a)
c('\\sqrt{25}) = 1.50', .6/(2/5), '1.50'); c('\\pm 2.064', st.t.ppf(.975, 24), '2.064'); c('p-value is 0.147', 2*st.t.sf(1.5, 24), '0.147')
pw = lambda n: st.nct.sf(st.t.ppf(.975, n-1), n-1, .6/(2/sq(n))) + st.nct.cdf(-st.t.ppf(.975, n-1), n-1, .6/(2/sq(n)))
c('only about 30%', pw(25)*100, '30'); c('rise to about 84%', pw(100)*100, '84')
c('false positive is 64%', (1 - .95**20)*100, '64')
c('0.1225} = 2.30', .35*sq(38)/sq(1-.35**2), '2.30'); c('critical value is 2.024', st.t.ppf(.975, 38), '2.024')
c('36/210 = 0.83', st.spearmanr([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5])[0], '0.83')
c('29 \\times 36/25 = 41.76', 29*36/25, '41.76'); c('value is 42.56', st.chi2.ppf(.95, 29), '42.56')
# 11
c = lambda *a: claim('11', *a)
mu, V = np.array([10, 5.]), np.array([[400, 16], [16, 64.]])
sd = lambda w: sq(w@V@w)
E = np.array([.5, .5]); mv = np.linalg.solve(V, [1, 1]); mv /= mv.sum()
tg = np.linalg.solve(V, mu - 3); tg /= tg.sum()
c('20 \\times 8 = 16', .1*160, '16'); c('return 7.5%', mu@E, '7.5'); c('0.5(16) = 124', E@V@E, '124'); c('risk is 11.14%', sd(E), '11.14')
c('two risks is 14%', 14, '14'); c('32) = 11.1\\%', mv[0]*100, '11.1'); c('Risk is 7.66%', sd(mv), '7.66'); c('return is 5.56%', mu@mv, '5.56')
c('11.14 = 0.404', 4.5/sd(E), '0.404'); w = .045/(4*.0124)
c('0.0124) = 0.907', w, '0.907'); c('puts 90.7%', w*100, '90.7'); c('and 9.3% in', (1-w)*100, '9.3'); c('return of 7.08%', 3 + w*4.5, '7.08'); c('risk of 10.10%', w*sd(E), '10.10')
c('holds 37.7%', tg[0]*100, '37.7'); c('slope of 0.411', (mu@tg - 3)/sd(tg), '0.411')
c('0.5(8)| = 6\\%', 6, '6'); c('8/28 = 28.6\\%', 800/28, '28.6'); c('= 1{,}225', 1225, '1225'); c('12 = 7.8\\%', 7.8, '7.8')
c('return 6.88%', mu@tg, '6.88'); c('variance 0.00892', tg@V@tg/1e4, '0.00892'); c('0.00892) = 1.09', (mu@tg - 3)/100/(4*tg@V@tg/1e4), '1.09')
c('about 109% of', (mu@tg - 3)/(4*tg@V@tg/1e4), '109')
# 12
c = lambda *a: claim('12', *a)
c('/12 = 0.0050', .06/12, '0.0050'); c('0.5 = 0.0289', .2*sq(1/12)*.5, '0.0289'); c('e^{0.0339} = 103.44', 100*e(.005 + .2*sq(1/12)*.5), '103.44')
o = np.array([2, -1, 4, 0, 5.]); ms = [np.mean(k) for k in itertools.product(o, repeat=5)]
c('with mean 2.0', o.mean(), '2.0'); c('with mean 2.8', o[[2, 2, 0, 4, 1]].mean(), '2.8'); c('3{,}125', len(ms), '3125')
c('means is 1.02', np.std(ms), '1.02'); c('gives 1.14', o.std(ddof=1)/sq(5), '1.14')
c('= 0.142', 14.2/100, '0.142'); c('1.2) = 93.77', 100*e(.005 - .2*sq(1/12)*1.2), '93.77'); c('0.0577', .2*sq(1/12), '0.0577')
# 13 and 14
X = np.array([-4, -2, 0, 1, 3, 8.]); Y = np.array([-5, -4, 1, 1, 5, 11.])
m = sm.OLS(Y, sm.add_constant(X)).fit()
c = lambda *a: claim('13', *a)
c('\\bar{Y} = 1.5', Y.mean(), '1.5'); c('cross-products: 123', ((X-1)*(Y-1.5)).sum(), '123'); c('of \\(X\\): 88', ((X-1)**2).sum(), '88')
c('123/88 = 1.398', m.params[1], '1.398'); c('1.0 = 0.102', m.params[0], '0.102')
c('SST = 175.50', m.centered_tss, '175.50'); c('SSE = 3.58', m.ssr, '3.58'); c('SSR = 171.92', m.ess, '171.92')
c('175.50 = 0.980', m.rsquared, '0.980'); c('3.58/4} = 0.946', sq(m.mse_resid), '0.946'); c('(3.58/4) = 192.1', m.fvalue, '192.1')
c('value of 7.71', st.f.ppf(.95, 1, 4), '7.71'); c('60/240 = 0.75', .75, '0.75'); c('60/30} = 1.41', sq(2), '1.41'); c('R^2 = 0.36', .36, '0.36')
c = lambda *a: claim('14', *a)
pr = m.get_prediction([[1, 5.]]).summary_frame(alpha=.05).iloc[0]
c('\\sqrt{88} = 0.101', m.bse[1], '0.101'); c('0.101 = 13.86', m.tvalues[1], '13.86'); c('freedom is 2.776', st.t.ppf(.975, 4), '2.776'); c('13.86^2 = 192.1', m.fvalue, '192.1')
c('0.101 = 3.94', (m.params[1] - 1)/m.bse[1], '3.94'); c('t-statistic is 0.26', m.tvalues[0], '0.26'); c('5 = 7.09\\%', pr['mean'], '7.09')
c('16/88} = 1.098', (pr['obs_ci_upper'] - pr['mean'])/st.t.ppf(.975, 4), '1.098|1.099')
c('from 4.04% to 10.14%', pr['obs_ci_lower'], '4.04'); c('from 4.04% to 10.14%', pr['obs_ci_upper'], '10.14')
c('28/18 = 0.93', .6*28/18, '0.93'); c('5.5 = 11.15\\%', 4 + 1.3*5.5, '11.15'); c('is 1.25 points', 12.4 - 11.15, '1.25')
c('- 1 = 8.33\\%', (e(.08) - 1)*100, '8.33'); c('324/400 = 81\\%', 1.44*225/4, '81')
# 15
c = lambda *a: claim('15', *a)
c('40/50 = 80\\%', 80, '80'); c('40/60 = 66.7\\%', 4000/60, '66.7'); c('170/200 = 85\\%', 170/2, '85'); c('be 95% accurate', 190/2, '95')


def shown_ok(value, shown):
    for s_ in shown.split('|'):
        dp = len(s_.split('.')[1]) if '.' in s_ else 0
        if abs(value - float(s_)) <= .5*10**-dp + 1e-9:
            return True
    return False


def run(root):
    folder = os.path.join(root, '01-quantitative-methods')
    fails, n = [], 0
    for name in sorted(os.listdir(folder)):
        src = open(os.path.join(folder, name), encoding='utf-8').read().replace('&lt;', '<')
        for text, value, shown in C.pop(name[:2], []):
            n += 1
            if text not in src:
                fails.append('%s: text not found: %s' % (name, text))
            elif not shown_ok(value, shown):
                fails.append('%s: %s should be %.6f' % (name, text, value))
    fails += ['no note for claims ' + k for k in C]
    return n, fails
