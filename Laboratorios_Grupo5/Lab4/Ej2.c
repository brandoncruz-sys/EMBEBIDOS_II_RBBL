#include <stdint.h>
#include <stdbool.h>

#include "inc/hw_ints.h"
#include "inc/hw_memmap.h"

#include "driverlib/sysctl.h"
#include "driverlib/gpio.h"
#include "driverlib/timer.h"
#include "driverlib/interrupt.h"


uint32_t reloj;

int numero = 0;


void Timer0IntHandler(void)
{

    TimerIntClear(TIMER0_BASE,TIMER_TIMA_TIMEOUT);


    numero++;


    if(numero > 9)
    {
        numero = 0;
    }


    if(numero == 0)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x00);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x00);
    }


    if(numero == 1)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x02);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x00);
    }


    if(numero == 2)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x01);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x00);
    }


    if(numero == 3)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x03);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x00);
    }


    if(numero == 4)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x00);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x10);
    }


    if(numero == 5)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x02);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x10);
    }


    if(numero == 6)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x01);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x10);
    }


    if(numero == 7)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x03);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x10);
    }


    if(numero == 8)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x00);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x01);
    }


    if(numero == 9)
    {
        GPIOPinWrite(GPIO_PORTN_BASE,0x03,0x02);
        GPIOPinWrite(GPIO_PORTF_BASE,0x11,0x01);
    }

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

    SysCtlPeripheralEnable(SYSCTL_PERIPH_GPIOF);



    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPION))
    {
    }


    while(!SysCtlPeripheralReady(SYSCTL_PERIPH_GPIOF))
    {
    }



    GPIOPinTypeGPIOOutput(GPIO_PORTN_BASE,0x03);

    GPIOPinTypeGPIOOutput(GPIO_PORTF_BASE,0x11);



    SysCtlPeripheralEnable(SYSCTL_PERIPH_TIMER0);



    TimerConfigure(
            TIMER0_BASE,
            TIMER_CFG_PERIODIC);



    // 2 segundos

    TimerLoadSet(
            TIMER0_BASE,
            TIMER_A,
            reloj*2);



    IntEnable(INT_TIMER0A);



    TimerIntEnable(
            TIMER0_BASE,
            TIMER_TIMA_TIMEOUT);



    IntMasterEnable();



    TimerEnable(
            TIMER0_BASE,
            TIMER_A);



    while(1)
    {

    }

}
