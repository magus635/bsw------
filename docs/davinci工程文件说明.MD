### Davinci Configurator工程路径：D:\MotorControlSolution\mcuapp\Applications\SipAddon\StartApplication
* 工程路径\Appl\GenData：该路径主要是Configurator生成的配置文件
* 工程路径\Appl\GenData\src：MCAL生成的配置文件，手动Copy到此路径，参考下述EB工程信息介绍
* 工程路径\Appl\GenData\include：MCAL生成的配置头文件，手动Copy到此路径，参考下述EB工程信息介绍
* 工程路径\Appl\Include：该路径下的头文件没有引用。
* 工程路径\Appl\Source：该路径主要用于存放生成的Application Template，包含头文件和源文件（Developer配置，
Configurator生成，例如Mcu开头的.c文件）。除上述应用外，项目的启动文件，用户代码（中断函数）和一些CDD驱动源码（\Cdd子路径，包括个人手动开发的一些源代码和配置文件，没有工具，例如E2E，GD3160；以及一些使用工具开发的配置，例如VX1000和）和配置文件均放在该路径下.
* 工程路径\Appl\SourceCore1：Core1相关的代码，包含相关驱动初始化、状态机和算法。

### BSW组件（非MCAL）路径：D:\MotorControlSolution\mcuapp\Components
* BSW组件路径的各个子路径包含BSW协议栈组件和OS相关的源码、Generator、组件Model、技术手册和Makefile编译脚本，有些组件只包含部分以上信息，路径分别如下:
* BSW组件路径\组件名\implementation
* BSW组件路径\组件名\GeneratorMsr
* BSW组件路径\组件名\BSWMD
* BSW组件路径\组件名\Documentation
* BSW组件路径\组件名\Make
* 需要补充说明，BSW组件路径下只包含了MCAL组件的Makefile信息，其所在路径如下：
BSW组件路径\Mcal_Tha62x\Make\Mcal_Tha62x_rules.mak，此文件中包含了MCAL源代码（包含MCAL和SDK组件）路径。


### MCAL路径：D:\MotorControlSolution\mcuapp\ThirdParty
该路径下包含了MCAL的.c源文件和头文件，编译时用到涉及MCAL或SDK的源码和头文件均来自该路径。


### Demo Components路径：D:\MotorControlSolution\mcuapp\DemoComponents
该路径下子路径的Implementation未被直接使用，而仅作为Demo参考，且源文件和头文件均以”_”开头，项目真正使用的相关文件和头文件以此Demo为基础进行开发，且被放置在上述”工程路径\Appl\Source”路径下。
但vLinkGen，vBaseEnv，vBRS都存在BSWMD，且在项目中使用的是该MD，导入DavinciConfigurator，生成的配置都在”工程路径\Appl\GenData”。且vLinkGen组件提供了Makefile文件（在vLinkGen\Make路径下）


### EB工程和生成的MCAL配置文件信息
关于上述MCAL的头文件和配置文件路径，对应的EB工程原来存放在ThirdParty路径下，后面认为MCAL配置与项目工程应用有关，因此将EB工程存放在如下路径，其生成的MCAL配置文件和头文件均从此路径Copy至上述工程路径\Appl\GenData\src和工程路径\Appl\GenData\include
EB工程路径：工程路径\TresosMcalProject


### 编译
Makefile主路径:
D:\MotorControlSolution\mcuapp\Applications\SipAddon\StartApplication\Appl\Makefile
MCAL和BSW组件编译配置，配置使用了哪些MCAL组件和BSW组件：
D:\MotorControlSolution\mcuapp\Applications\SipAddon\StartApplication\Appl\Makefile.project.part.defines
 ![alt text](image.png)
最终调用”BSW组件路径\组件名\Make”路径下的xxx_rules.mak，实现源文件和头文件编译路径选择。MCAL的源文件和头文件编译选择也是同样道理，在上述提到的BSW组件路径\Mcal_Tha62x\Make\Mcal_Tha62x_rules.mak，确定了MCAL和SDK源码路径。
