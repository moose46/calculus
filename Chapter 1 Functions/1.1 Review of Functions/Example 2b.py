from math import sqrt

import helpers as h

func_y = lambda t : round(sqrt(4- t**2),2)
# h.test()
# h.test1()
x_data = []
y_data = []
for x in h.np.arange(-2,2.1,.2):
    x_data.append(round(x.item(),2))
    y_data.append(func_y(x))

# plot
fig, ax = h.plt.subplots()

ax.set(xlim=(-3, 3), xticks=h.np.arange(-1, 5),
       ylim=(-1, 3), yticks=h.np.arange(-1, 5))
ax.grid(True)
ax.plot(x_data, y_data, linewidth=1.0, color='red',  marker='.')
ax.set(xlabel="X DATA", ylabel="Y DATA",title="Example 2B")
ax.spines['left'].set_color('green')     # Y-axis color
ax.spines['left'].set_linewidth(3)     # Y-axis thickness
ax.spines['bottom'].set_color('green') # X-axis color
ax.spines['bottom'].set_linewidth(3)   # X-axis thickness
ax.spines['left'].set_position(('data', 0))
ax.spines['bottom'].set_position(('data', 0))

h.plt.show()
