#include <control.h>
int main(){for(unsigned t:{650u,750u,12350u}) printf("%u %.3f %.3f %d\n",t,eyes::blink(t,600),eyes::pulse(t,11400,950,13750,830),eyes::animation(eyes::Show,t).lid);}
