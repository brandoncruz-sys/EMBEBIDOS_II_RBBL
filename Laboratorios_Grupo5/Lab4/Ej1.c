#include <stdint.h>
#include <stdbool.h>

#include "inc/hw_ints.h"
#include "inc/hw_memmap.h"
#include "driverlib/sysctl.h"
#include "driverlib/gpio.h"
#include "driverlib/timer.h"
#include "driverlib/interrupt.h"


uint32_t reloj;

int led = 0;


void Timer0IntHandler(void)
{
    TimerIntClear(TIMER0_BASE,TIMER_TIMA_TIMEOUT);


    if(led == 0)
    {
        led = 0x02;
    }
    else
    {
        led = 0x00;
    }


    GPIOPinWrite(GPIO_PORTN_BASE,0x03,led);

}



int main(void)
{

    reloj = SysCtlClockFreqSet(
        SYSCTL_XTAL_25MHZ |
        SYSCTL_OSC_MAIN |
        SYSCTL_USE_PLL |
        SYSCTL_CFG_VCO_240,
        120000000);


    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPION);


    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPION))
    {
    }


    GPIOPinTypeGPIOOutput(GPIO_PORTN_BASE,0x03);



    SysCtlPeripheralEnable(SYSCTL_PERIPH_TIMER0);


    TimerConfigure(TIMER0_BASE,TIMER_CFG_PERIODIC);


    // 1 segundo
    TimerLoadSet(TIMER0_BASE,TIMER_A,reloj*3);



    IntEnable(INT_TIMER0A);


    TimerIntEnable(TIMER0_BASE,TIMER_TIMA_TIMEOUT);


    IntMasterEnable();


    TimerEnable(TIMER0_BASE,TIMER_A);



    while(1)
    {

    }

}
