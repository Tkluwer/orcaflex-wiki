---
title: "Python external function examples: PID controller"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,PIDcontroller.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "28634df52b25a5110f9657c6b6df01d1e6d4be76.html"
topics: ["python-external-functions", "examples", "pid-controller", "heave-compensation", "winch", "state-storage", "implicit-integration", "object-extra", "object-tags"]
entities_referenced: ["Winch", "ExternalFunctionInfo"]
concepts_referenced: ["pid-control", "heave-compensation", "state-storage", "store-state", "initialise", "calculate", "new-time-step", "implicit-integration", "object-extra", "object-tags", "json-serialization", "control-start-time"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctionexamples,Introduction.md", "Nativeexternalfunctionexamples,PIDcontroller.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: PID controller

## Summary
This page documents a Python external function example implementing a generic PID controller for heave-compensated winch operations. The controller form is $\text{Winch payout rate} = k_0 + k_P e + k_I \int{e dt} + k_D \frac{de}{dt}$. Configuration parameters are read from winch object tags. Key implementation details include: state management via `StoreState`/`Initialise` with JSON serialization for pause/resume support, handling of implicit integration iterations via `info.NewTimeStep`, use of `ObjectExtra` for specifying controlled variable details (e.g., `RigidBodyPos` for buoy position), and a `ControlStartTime` parameter for delayed controller activation.

## Key Content

### Overview
This example models a subsea template being lowered by a heave compensated winch from the stern of a handling vessel. The Python external function that implements the compensation system uses a generic PID controller (Proportional, Integral, Differential) that we have implemented in a fairly general manner, so that it could be used for other control purposes as well, with only small changes.

This example comprises OrcaFlex file `HeaveCompensatedWinch.dat` and Python script `PIDController.py`.

In OrcaFlex, open the model `HeaveCompensatedWinch.dat`. On the Control page of the Winch data form, the winch dynamics mode is set to pay out at a rate determined by `PIDWinchControl`, which is an external function variable data source that is specified, on the variable data form, to be the class `PIDController` in the Python module `PIDController.py`.

The winch tags (defined on the data form) contain text strings that specify various model-specific parameters for the controller. These are read by the external function and are used as parameters to the PID controller that controls the winch wire payout.

For the first part of the simulation the controller is not active, since the `ControlStartTime` is specified to be 20 seconds in the winch object tags. So, until simulation time t=20 seconds the winch has a constant length of wire paid out. At time t=20 seconds, the PID controller becomes active and after that the winch wire is paid out and controlled in order to lower the Template to a Z coordinate of -85m and then keep it steady at that depth.

### Controller Theory
The PID controller has the following form:

\begin{equation*}
\text{Winch payout rate} = k_0 + k_P e + k_I \int{e dt} + k_D \frac{de}{dt}
\end{equation*}

where:

- $e$ = error signal, which in this example is $e$ = TargetValue - Template Z
- $k_0$, $k_P$, $k_I$, and $k_D$ are control parameters of the PID controller, specified in the winch object tags.

### Code details
`Initialise` sets up some object variables, `periodNow` and `ObjectExtra`, that will be needed in the `Calculate` method to ask OrcaFlex for the current value of the controlled variable.

It then gets the parameters, which are specified in winch object tags. If this is a new simulation then `info.StateData` will be `None`, so it initialises the controller. But if a saved simulation file is being opened then `info.StateData` will contain the state that the `StoreState` method saved, so that state is restored.

`ObjectExtra` contains any extra information that is needed when a result value is requested. In this example the controlled variable is a buoy Z-coordinate, and this depends on the Position on the buoy, which is specified on the OrcaFlex results form when that result is requested. In Python this is defined by `ObjectExtra.RigidBodyPos` (this attribute of `ObjectExtra` is also used for vessels, which are also rigid bodies in OrcaFlex). Some OrcaFlex result values (e.g. winch tension) do not require any extra information, in which case `ObjectExtra` is not needed. But others require different extra information to define them e.g. winch Connection Force requires `ObjectExtra.WinchConnectionPoint` and many line results require `ObjectExtra` attributes such as `NodeNum` or `ArcLength` to be set.

In the `Calculate` method the controller is not active until simulation time reaches the `ControlStartTime`. Before this time the `Calculate` method does nothing, so the controlled value (winch payout rate) stays at the *initial value*, which is zero.

The OrcaFlex model can perform multiple calculations in a single time step e.g. if implicit integration is used, since then each time step is an iterative calculation. Because of this the `Calculate` method must be careful to only step forward when this is a new time step, which is indicated by `info.NewTimeStep`.

The Python code implements the controller theory given above. The controller needs to maintain calculation data from the previous time step, in order to calculate the integral and differential parts of the control. This is done using two instances (`self.prev` and `self.now`) of a `PIDstate` helper class. The *e.dt* and *de/dt* terms in the control equation cannot be calculated on the first time step of control, since no `self.prev` data is available. So for this first time step these terms are set to the **Initial e/D** and **Initial De** values specified in the winch object tags.

The `StoreState` method is called if the simulation is saved to a file. It uses the Python `json` module to save the current state of the controller as a string in `info.StateData`, which OrcaFlex saves in the simulation file. When the simulation is re-loaded OrcaFlex calls the external function's `Initialise` method with this data put back into `info.StateData`, so that the `Initialise` method can restore the controller state to what it was when the simulation was saved.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Nativeexternalfunctionexamples,PIDcontroller.md|Native PID Controller Example]] -- C++ version
