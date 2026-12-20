// External pod supervisory reference, one poll per millisecond.
// Hardware must independently interrupt both paths on loss of GOOD, STOP or watchdog.
// The carrier has no on-board latch. Do not run this in the ESP motion loop.
struct Interlock {
 enum State {Locked, Ready, Pressed, Starting, Live};
 State state=Locked;
 enum Feedback {Discharged, Ramp, On, Invalid};
 unsigned ticks=0,stable=0;
 State go(State s){ticks=stable=0;return state=s;}
 State step(bool good,bool arm,bool reset,bool pitch_idle,bool yaw_idle,Feedback vm){
  const bool vm_ok=vm==On;
  const bool idle=pitch_idle&&yaw_idle;
  if(vm==Invalid||!good||!arm||(state!=Live&&!idle))return go(Locked);
  switch(state){
   case Locked:
    if(reset||vm!=Discharged)ticks=0;
    else if(++ticks>=250)return go(Ready);
    break;
   case Ready:
    if(vm!=Discharged)return go(Locked);
    if(reset)return go(Pressed);
    break;
   case Pressed:
    if(vm!=Discharged||++ticks>2000)return go(Locked);
    if(!reset)return go(ticks>=50?Starting:Locked);
    break;
   case Starting:
    if(reset||++ticks>250)return go(Locked);
    if(!vm_ok)stable=0;
    else if(++stable>=20)return go(Live);
    break;
   case Live:if(!vm_ok||reset)return go(Locked);
  }
  return state;
 }
 bool motor_power()const{return state==Starting||state==Live;}
 bool closes_w5()const{return state==Live;}
};
