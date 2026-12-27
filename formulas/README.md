# Formula collection

[Catalog home](../README.md) · [Machine-readable entries](entries.json) · [Provenance](PROVENANCE.md) · [Reference data](provenance.json)

These 89 restatements use local symbols and omit source-specific examples. Each formula stands on its own. Repeated forms are grouped where possible. Some entries express standard methods, others describe proposed models or tests. They do not add to the theorem count.

A **definition** introduces a quantity. A **score** depends on a chosen measurement scale. A **condition** states a constraint or comparison. A **model** specifies a possible relationship. A **conjecture** needs a test or proof. An **algorithm** describes a calculation.

| Topic | IDs | Entries |
|---|---|---:|
| [State and change](#state-and-change) | F001–F019 | 19 |
| [Reachability and rates](#reachability-and-rates) | F020–F038 | 19 |
| [Representation and influence](#representation-and-influence) | F039–F065 | 27 |
| [Decisions and evidence](#decisions-and-evidence) | F066–F073 | 8 |
| [Numerical methods](#numerical-methods) | F074–F089 | 16 |

## State and change

### F001 · Fixed dynamics

**Model** · The same rule updates a state given an external input at each step.

$$
s_{t+1}=F(s_t,e_t)
$$

### F002 · Changing dynamics

**Model** · The transition rule may itself vary over time.

$$
s_{t+1}=F_t(s_t,e_t)
$$

### F003 · Extended state

**Definition** · Record representation, generator, adoption, execution, reachable frontier, capability, resources and constraints in that order.

$$
z=(r,g,a,x,p,c,b,k)
$$

### F004 · Reduced state

**Definition** · Track representation, generator quality, reachable set, alignment and budget.

$$
s=(r,g,P,a,b)
$$

### F005 · State increment

**Definition** · Use a state space with subtraction.

$$
\Delta s_t=s_{t+1}-s_t
$$

### F006 · Preserved quantity

**Condition** · An update preserves the chosen observable I.

$$
I(s_{t+1})=I(s_t)
$$

### F007 · Net change

**Definition** · Compare endpoints of the same scalar measurement.

$$
\Delta y=y_{\mathrm{end}}-y_{\mathrm{start}}
$$

### F008 · Generator quality

**Model** · Inputs are efficiency, compression, accessibility and transferability. The function remains unspecified.

$$
g=f(\eta,k,a,u)
$$

### F009 · Adoption scales

**Condition** · Use a fraction or an amount bounded by available capacity g. These are alternative conventions.

$$
0\le a\le 1\quad\text{or}\quad 0\le a\le g
$$

### F010 · Execution gate

**Condition** · Zero execution blocks propagation of a proposed change in this model.

$$
0\le x\le 1
$$

### F011 · Capability function

**Model** · The reachable frontier p and resource budget b are inputs.

$$
c=f(p,b)
$$

### F012 · Additive update

**Model** · Represent a change in a scalar component as an increment.

$$
y_{t+1}=y_t+\Delta y_t
$$

### F013 · Observation pipeline

**Model** · The observation map O is followed by a representation map R.

$$
m_t=R(O(x_t))
$$

### F014 · Action selection

**Model** · The generator maps the current model to an action.

$$
u_t=G(m_t)
$$

### F015 · Budgeted capability

**Model** · Evaluate a generator with a model and a budget.

$$
c_t=f(G,m_t,b_t)
$$

### F016 · Prediction discrepancy

**Definition** · Compare a prediction with the observed value using a specified discrepancy.

$$
e_t=d(\hat y_t,y_t)
$$

### F017 · Two update rules

**Model** · The model and generator can respond differently to the same error.

$$
m_{t+1}=F(m_t,e_t),\quad g_{t+1}=U(g_t,e_t)
$$

### F018 · Coupled update

**Model** · The reachable set uses the updated representation and generator. Alignment and budget use the preceding state.

$$
r'=R(e),\quad g'=U(g,e),\quad P'=T(r',g'),\quad a'=A(s),\quad b'=B(s)
$$

### F019 · Controlled increment

**Model** · The increment depends on generator, environment and control variables.

$$
s_{t+1}=s_t+D(g_t,e_t,a_t)
$$

## Reachability and rates

### F020 · Reachable set

**Definition** · Count reachable states in a finite state space.

$$
P_t\subseteq S,\quad p_t=\lvert P_t\rvert
$$

### F021 · Frontier growth

**Definition** · Net size change can conceal replacement of old states.

$$
\Delta p_t=\lvert P_{t+1}\rvert-\lvert P_t\rvert
$$

### F022 · Expansion efficiency

**Score** · Measure net gain in reachable states per positive resource budget.

$$
\eta=\Delta p/b
$$

### F023 · Transformations per description unit

**Score** · N counts reachable transformations and L is positive representation complexity.

$$
d=N/L
$$

### F024 · Search yield

**Score** · Count useful states discovered per positive search cost.

$$
\eta=n/c
$$

### F025 · Adaptation density

**Score** · Divide a specified amount of adaptive change by positive resources spent.

$$
d=u/b
$$

### F026 · Capability efficiency

**Score** · C is positive total cost over the interval.

$$
\eta=\Delta c/C
$$

### F027 · Discrete velocity and acceleration

**Definition** · Use equal time steps of length h greater than zero.

$$
v_t=(y_{t+1}-y_t)/h,\quad a_t=(v_{t+1}-v_t)/h
$$

### F028 · Continuous rates

**Definition** · Requires a twice differentiable capability curve.

$$
v=c'(t),\quad a=c''(t)
$$

### F029 · Generator change rate

**Definition** · The second expression is a finite difference estimate over a positive time step.

$$
\omega=g'(t),\quad \widehat\omega=\Delta g/h
$$

### F030 · Frontier increment proxy

**Score** · Compare successive increments per time step. This proxy uses one division by h.

$$
q_t=(\Delta p_{t+1}-\Delta p_t)/h
$$

### F031 · Relative second difference

**Score** · Compare matched time grids. The denominator must be nonzero and its sign matters.

$$
\rho=\Delta^2 c_A/\Delta^2 c_B
$$

### F032 · Improvement ratio

**Score** · Divide improvement generated by a positive amount consumed in comparable units.

$$
r=u/v
$$

### F033 · Bottleneck rate

**Model** · Use four serial stages with rates in common units. One example is discovery, transmission, adoption and implementation.

$$
v=\min(v_1,v_2,v_3,v_4)
$$

### F034 · Net growth

**Model** · Generation and constraints contribute opposing rates.

$$
c'(t)=g(t)-b(t)
$$

### F035 · Accelerating expansion

**Condition** · Test whether the expansion rate increases across equal intervals.

$$
v_t=\Delta p_t/h,\quad v_{t+1}>v_t
$$

### F036 · Temporal ordering

**Conjecture** · A change in the generator is proposed to precede acceleration, which precedes a detectable capability gain.

$$
t_g<t_a<t_c
$$

### F037 · Mediated gains

**Conjecture** · Assume model agreement remains high. Each proposed implication needs a separate test.

$$
\Delta g>0\Rightarrow\Delta p>0\Rightarrow\Delta c>0
$$

### F038 · Equal levels with different slopes

**Condition** · Match two systems at an instant and compare their rates.

$$
c_1(t)=c_2(t),\quad c_1'(t)\ne c_2'(t)
$$

## Representation and influence

### F039 · Transformation invariance

**Condition** · The selected measurement is unchanged by a transformation.

$$
I(T(x))=I(x)
$$

### F040 · Two-part description length

**Model** · Choose an attainable minimum of the combined lengths for a model and its residual data.

$$
m^*\in\arg\min_m[L(m)+L(x\mid m)]
$$

### F041 · Description efficiency

**Score** · Q measures predictive or explanatory utility and L is positive description length.

$$
\eta=Q/L
$$

### F042 · Reconstruction efficiency

**Score** · R measures reconstruction quality and B is positive storage cost.

$$
\eta=R/B
$$

### F043 · Multiplicative fitness

**Score** · Combine prediction, compression and consistency scores and divide by positive complexity.

$$
F=pks/L
$$

### F044 · Representation selection

**Score** · Sum prediction, compression, transfer and causal validity on chosen scales. A maximizer must exist.

$$
S(r)=p(r)+k(r)+t(r)+v(r),\quad r^*\in\arg\max_r S(r)
$$

### F045 · Compression without predictive loss

**Condition** · Compare both representations on the same prediction task.

$$
L_2<L_1,\quad Q_2\ge Q_1
$$

### F046 · Low-dimensional approximation

**Condition** · The dimension reduction and score tolerances must be specified for a test.

$$
\dim R\ll\dim X,\quad Q(R)\approx Q(X)
$$

### F047 · Potential outcome contrast

**Definition** · Compare two potential outcomes for the same target. This alone gives no identification procedure.

$$
\tau=Y(1)-Y(0)
$$

### F048 · Distributional separation

**Score** · Compare distributions over the same outcome space under two conditions. A conditional comparison alone does not establish a causal effect.

$$
D_{\mathrm{KL}}(P_1\Vert P_0)
$$

### F049 · Pairwise model divergence

**Score** · Compare two model distributions in a specified direction.

$$
d_{ij}=D_{\mathrm{KL}}(P_i\Vert P_j)
$$

### F050 · Replacement sensitivity

**Score** · Measure the distance between futures under two alternative components.

$$
\Delta=d(F_s,F_{s'})
$$

### F051 · Opposing contributions

**Definition** · Keep both expansion and constraint components alongside their net difference.

$$
\phi=\phi_+-\phi_-,\quad z=(\phi_+,\phi_-)
$$

### F052 · Influence rate

**Definition** · Measure change in influence over a positive duration h.

$$
v=\Delta\phi/h
$$

### F053 · Accumulated influence

**Model** · Weight a rate by a dependency factor and assume their product is integrable.

$$
\Phi(t)=\int_0^t v(u)D(u)\,du
$$

### F054 · Agreement from discrepancy

**Score** · If a unit interval score is desired, first choose a discrepancy in the unit interval.

$$
a=1-D(m,x)
$$

### F055 · Declining discrepancy

**Condition** · A local target for a differentiable error signal.

$$
D'(t)<0
$$

### F056 · Capability gap

**Definition** · Compare capability and alignment only on compatible scales.

$$
d=c-a
$$

### F057 · Tracking growth

**Condition** · A proposed constraint on relative rates under compatible scaling.

$$
a'(t)\ge c'(t)
$$

### F058 · Minimum agreement gate

**Condition** · A proposed acceptance condition for generator improvements.

$$
\Delta g>0\Rightarrow a\ge a_{\min}
$$

### F059 · Directional agreement

**Condition** · Require a positive inner product between a change vector and a target direction.

$$
u\cdot v>0
$$

### F060 · Weighted capability

**Score** · Weight capability by an alignment factor.

$$
c^*=ca
$$

### F061 · Multiplicative progress

**Score** · Multiply representation quality, generator improvement, propagation rate and alignment on specified scales.

$$
p=rgva
$$

### F062 · Risk proxy

**Score** · Combine capability, speed and misalignment. Calibration would be needed to interpret this as risk.

$$
q=cvm
$$

### F063 · Weighted expansion

**Score** · Weight frontier growth per positive time interval by alignment and influence.

$$
J=\Delta p\,a\,\phi/h
$$

### F064 · Collective advantage

**Conjecture** · This comparison requires a common additive performance scale and matched resources.

$$
c_{\mathrm{group}}>\sum_i c_i
$$

### F065 · Additive contributions

**Model** · Include a separate interaction contribution alongside two individual terms.

$$
g=g_1+g_2+g_{12}
$$

## Decisions and evidence

### F066 · Marginal returns

**Definition** · Differentiate a value function with respect to exploration and exploitation budgets measured in the same units.

$$
m_1=\partial V/\partial b_1,\quad m_2=\partial V/\partial b_2
$$

### F067 · Local allocation rule

**Model** · Increase allocation to the higher marginal return when feasible. Ties are unspecified.

$$
m_1>m_2\Rightarrow\Delta b_1>0,\quad m_2>m_1\Rightarrow\Delta b_2>0
$$

### F068 · Adaptive allocation

**Conjecture** · Compare performance against single-mode policies on changing held-out tasks under equal budgets.

$$
V_{\mathrm{switch}}>\max(V_{\mathrm{explore}},V_{\mathrm{exploit}})
$$

### F069 · Group evidence

**Definition** · Take the strongest reliability-weighted item of each sign within a group. In this restatement a missing sign contributes zero.

$$
u_g^\pm=\max_{i\in G_g^\pm}(s_i r_i)
$$

### F070 · Weighted evidence totals

**Definition** · Use nonnegative strengths, reliabilities and contradiction penalty.

$$
P=\sum_g u_g^+,\quad N=\lambda\sum_g u_g^-
$$

### F071 · Evidence balance

**Score** · Require nonnegative totals with positive sum. Keep missing evidence separate. This score is not a probability.

$$
f=(P-N)/(P+N),\quad -1\le f\le 1
$$

### F072 · Probe priority

**Score** · Divide estimated diagnostic value by positive acquisition cost.

$$
q=v/c
$$

### F073 · Repeated cost

**Model** · Add setup cost, t periods at cost w each and n restarts at cost r each.

$$
C=s+tw+nr
$$

## Numerical methods

### F074 · Scale conversion

**Algorithm** · Convert offsets with a shared factor k and a positive destination scale s.

$$
(x',y')=(k/s)(x,y)
$$

### F075 · Proportional inset

**Algorithm** · Use a common inset fraction f on width w and height h.

$$
(\delta_x,\delta_y)=(fw,fh)
$$

### F076 · Equal gaps

**Algorithm** · Place n equal segments of width w in total length L with n greater than one. Negative gaps indicate overlap.

$$
g=(L-nw)/(n-1)
$$

### F077 · Nested scaling

**Algorithm** · Use the effective parent scale and unit scale at the root before local scaling.

$$
s_{\mathrm{eff}}=s_{\mathrm{local}}s_{\mathrm{parent}}
$$

### F078 · Anchor conversion

**Algorithm** · Align fractions u and v of two intervals using positive scales and target offset d.

$$
x=(x_0+u w_0)s_0/s_1+d-v w_1
$$

### F079 · Decimal rounding

**Algorithm** · For a positive step h, ties go toward positive infinity.

$$
q_h(x)=h\lfloor x/h+1/2\rfloor
$$

### F080 · Binary spacing

**Algorithm** · Spacing model for positive normal binary32 values within one exponent bin.

$$
h=2^{\lfloor\log_2 x\rfloor-23}
$$

### F081 · Nearest even grid point

**Algorithm** · Choose the nearest integer grid index, breaking exact ties toward the even index.

$$
q_h(x)=h\,\operatorname{roundEven}(x/h)
$$

### F082 · Saturated fraction

**Algorithm** · Use nonnegative x and positive m.

$$
f=\min(1,x/m)
$$

### F083 · Multiplicative recurrence

**Algorithm** · A deterministic sequence with positive integer modulus m.

$$
x_{t+1}=(16807x_t)\bmod m
$$

### F084 · Initial weight scale

**Algorithm** · Use positive layer widths and a draw u in the unit interval.

$$
s=\sqrt{6/(n_{\mathrm{in}}+n_{\mathrm{out}})},\quad w=s(2u-1)
$$

### F085 · Logistic function

**Algorithm** · Choose the branch that avoids a large positive exponent.

$$
\sigma(x)=\begin{cases}1/(1+e^{-x})&x\ge0\\e^x/(1+e^x)&x<0\end{cases}
$$

### F086 · Saturating activation

**Algorithm** · A clipped implementation of the hyperbolic tangent.

$$
f(x)=\begin{cases}-1&x<-20\\(e^{2x}-1)/(e^{2x}+1)&-20\le x\le20\\1&x>20\end{cases}
$$

### F087 · Two-layer predictor

**Algorithm** · Apply the hidden activation and output logistic function componentwise.

$$
h=f(Wx+b),\quad p=\sigma(Vh+c)
$$

### F088 · Linear predictor

**Algorithm** · Apply the logistic function directly to affine scores.

$$
p=\sigma(Wx+b)
$$

### F089 · Smoothed frequency

**Algorithm** · Use k positive observations out of n trials with zero through n successes.

$$
\hat p=(k+1)/(n+2)
$$
