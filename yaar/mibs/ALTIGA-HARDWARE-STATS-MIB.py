# SNMP MIB module (ALTIGA-HARDWARE-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-HARDWARE-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:47 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(alHardwareMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alHardwareMibModule")

(alHardwareGroup,
 alStatsHardware) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alHardwareGroup",
    "alStatsHardware")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

altigaHardwareStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 27, 2)
)
if mibBuilder.loadTexts:
    altigaHardwareStatsMibModule.setRevisions(
        ("2003-03-27 13:00",
         "2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaHardwareStatsMibModule.setLastUpdated("200303271300Z")
if mibBuilder.loadTexts:
    altigaHardwareStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaHardwareStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaHardwareStatsMibModule.setDescription("The Altiga Hardware Statistics MIB models counters and objects that are of management interest for the hardware. Acronyms The following acronyms are used in this document: CPU: Central Processing Unit MB: Megabyte MIB: Management Information Base PS: Power Supply RPM: Revolutions Per Minute SEP: Scalable Encryption Processor WAN: Wide Area Network ")


# Types definitions


# TEXTUAL-CONVENTIONS



class ConcentratorCard(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("sep", 2),
          ("dualT1Wan", 3),
          ("sepE", 4))
    )

    if mibBuilder.loadTexts:
        description = "Concentrator Card Type."


class ConcentratorType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("cxx", 1),
          ("c5", 2),
          ("c1", 3))
    )

    if mibBuilder.loadTexts:
        description = "Concentrator Type indicates the chassis type."


# MIB Managed Objects in the order of their OIDs

_AltigaHardwareStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaHardwareStatsMibConformance = _AltigaHardwareStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 27, 2, 1)
)
_AltigaHardwareStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaHardwareStatsMibCompliances = _AltigaHardwareStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 27, 2, 1, 1)
)
_AlStatsHardwareGlobal_ObjectIdentity = ObjectIdentity
alStatsHardwareGlobal = _AlStatsHardwareGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1)
)
_AlHardwareCpuVoltage_Type = Gauge32
_AlHardwareCpuVoltage_Object = MibScalar
alHardwareCpuVoltage = _AlHardwareCpuVoltage_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 1),
    _AlHardwareCpuVoltage_Type()
)
alHardwareCpuVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuVoltage.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuVoltage.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwareCpuVoltage.setDescription("The current CPU voltage in centivolts.")
_AlHardwareCpuVoltageAlarm_Type = TruthValue
_AlHardwareCpuVoltageAlarm_Object = MibScalar
alHardwareCpuVoltageAlarm = _AlHardwareCpuVoltageAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 2),
    _AlHardwareCpuVoltageAlarm_Type()
)
alHardwareCpuVoltageAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageAlarm.setDescription("The alarm status for CPU voltage. This alarm will fired when the CPU voltage is detected out of configured range.")
_AlHardwareCpuVoltageCount_Type = Counter32
_AlHardwareCpuVoltageCount_Object = MibScalar
alHardwareCpuVoltageCount = _AlHardwareCpuVoltageCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 3),
    _AlHardwareCpuVoltageCount_Type()
)
alHardwareCpuVoltageCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageCount.setDescription("The number of alarm events for CPU voltage.")
_AlHardwareCpuVoltageTime_Type = TimeTicks
_AlHardwareCpuVoltageTime_Object = MibScalar
alHardwareCpuVoltageTime = _AlHardwareCpuVoltageTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 4),
    _AlHardwareCpuVoltageTime_Type()
)
alHardwareCpuVoltageTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageTime.setDescription("The sysUptime at the time of the last change of alarm status for CPU voltage.")
_AlHardwarePs1Voltage3v_Type = Gauge32
_AlHardwarePs1Voltage3v_Object = MibScalar
alHardwarePs1Voltage3v = _AlHardwarePs1Voltage3v_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 5),
    _AlHardwarePs1Voltage3v_Type()
)
alHardwarePs1Voltage3v.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3v.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3v.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3v.setDescription("The current 3V voltage of Power Supply 1 in centivolts.")
_AlHardwarePs1Voltage3vAlarm_Type = TruthValue
_AlHardwarePs1Voltage3vAlarm_Object = MibScalar
alHardwarePs1Voltage3vAlarm = _AlHardwarePs1Voltage3vAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 6),
    _AlHardwarePs1Voltage3vAlarm_Type()
)
alHardwarePs1Voltage3vAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3vAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3vAlarm.setDescription("The alarm status for PS1 3v voltage. This alarm will fired when the 3v power supply 1 voltage is detected out of configured range.")
_AlHardwarePs1Voltage3vCount_Type = Counter32
_AlHardwarePs1Voltage3vCount_Object = MibScalar
alHardwarePs1Voltage3vCount = _AlHardwarePs1Voltage3vCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 7),
    _AlHardwarePs1Voltage3vCount_Type()
)
alHardwarePs1Voltage3vCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3vCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3vCount.setDescription("The number of alarm events for PS1 3v voltage.")
_AlHardwarePs1Voltage3vTime_Type = TimeTicks
_AlHardwarePs1Voltage3vTime_Object = MibScalar
alHardwarePs1Voltage3vTime = _AlHardwarePs1Voltage3vTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 8),
    _AlHardwarePs1Voltage3vTime_Type()
)
alHardwarePs1Voltage3vTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3vTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage3vTime.setDescription("The sysUptime at the time of the last change of alarm status for PS1 3v voltage.")
_AlHardwarePs1Voltage5v_Type = Gauge32
_AlHardwarePs1Voltage5v_Object = MibScalar
alHardwarePs1Voltage5v = _AlHardwarePs1Voltage5v_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 9),
    _AlHardwarePs1Voltage5v_Type()
)
alHardwarePs1Voltage5v.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5v.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5v.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5v.setDescription("The current 5V voltage of Power Supply 1 in centivolts.")
_AlHardwarePs1Voltage5vAlarm_Type = TruthValue
_AlHardwarePs1Voltage5vAlarm_Object = MibScalar
alHardwarePs1Voltage5vAlarm = _AlHardwarePs1Voltage5vAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 10),
    _AlHardwarePs1Voltage5vAlarm_Type()
)
alHardwarePs1Voltage5vAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5vAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5vAlarm.setDescription("The alarm status for PS1 5v voltage. This alarm will fired when the 5v power supply 1 voltage is detected out of configured range.")
_AlHardwarePs1Voltage5vCount_Type = Counter32
_AlHardwarePs1Voltage5vCount_Object = MibScalar
alHardwarePs1Voltage5vCount = _AlHardwarePs1Voltage5vCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 11),
    _AlHardwarePs1Voltage5vCount_Type()
)
alHardwarePs1Voltage5vCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5vCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5vCount.setDescription("The number of alarm events for PS1 5v voltage.")
_AlHardwarePs1Voltage5vTime_Type = TimeTicks
_AlHardwarePs1Voltage5vTime_Object = MibScalar
alHardwarePs1Voltage5vTime = _AlHardwarePs1Voltage5vTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 12),
    _AlHardwarePs1Voltage5vTime_Type()
)
alHardwarePs1Voltage5vTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5vTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Voltage5vTime.setDescription("The sysUptime at the time of the last change of alarm status for PS1 5v voltage.")
_AlHardwarePs2Voltage3v_Type = Gauge32
_AlHardwarePs2Voltage3v_Object = MibScalar
alHardwarePs2Voltage3v = _AlHardwarePs2Voltage3v_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 13),
    _AlHardwarePs2Voltage3v_Type()
)
alHardwarePs2Voltage3v.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3v.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3v.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3v.setDescription("The current 3V voltage of Power Supply 2 in centivolts.")
_AlHardwarePs2Voltage3vAlarm_Type = TruthValue
_AlHardwarePs2Voltage3vAlarm_Object = MibScalar
alHardwarePs2Voltage3vAlarm = _AlHardwarePs2Voltage3vAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 14),
    _AlHardwarePs2Voltage3vAlarm_Type()
)
alHardwarePs2Voltage3vAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3vAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3vAlarm.setDescription("The alarm status for PS2 3v voltage. This alarm will fired when the 3v power supply 2 voltage is detected out of configured range.")
_AlHardwarePs2Voltage3vCount_Type = Counter32
_AlHardwarePs2Voltage3vCount_Object = MibScalar
alHardwarePs2Voltage3vCount = _AlHardwarePs2Voltage3vCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 15),
    _AlHardwarePs2Voltage3vCount_Type()
)
alHardwarePs2Voltage3vCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3vCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3vCount.setDescription("The number of alarm events for PS2 3v voltage.")
_AlHardwarePs2Voltage3vTime_Type = TimeTicks
_AlHardwarePs2Voltage3vTime_Object = MibScalar
alHardwarePs2Voltage3vTime = _AlHardwarePs2Voltage3vTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 16),
    _AlHardwarePs2Voltage3vTime_Type()
)
alHardwarePs2Voltage3vTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3vTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage3vTime.setDescription("The sysUptime at the time of the last change of alarm status for PS2 3v voltage.")
_AlHardwarePs2Voltage5v_Type = Gauge32
_AlHardwarePs2Voltage5v_Object = MibScalar
alHardwarePs2Voltage5v = _AlHardwarePs2Voltage5v_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 17),
    _AlHardwarePs2Voltage5v_Type()
)
alHardwarePs2Voltage5v.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5v.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5v.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5v.setDescription("The current 5V voltage of Power Supply 2 in centivolts.")
_AlHardwarePs2Voltage5vAlarm_Type = TruthValue
_AlHardwarePs2Voltage5vAlarm_Object = MibScalar
alHardwarePs2Voltage5vAlarm = _AlHardwarePs2Voltage5vAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 18),
    _AlHardwarePs2Voltage5vAlarm_Type()
)
alHardwarePs2Voltage5vAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5vAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5vAlarm.setDescription("The alarm status for PS2 5v voltage. This alarm will fired when the 5v power supply 2 voltage is detected out of configured range.")
_AlHardwarePs2Voltage5vCount_Type = Counter32
_AlHardwarePs2Voltage5vCount_Object = MibScalar
alHardwarePs2Voltage5vCount = _AlHardwarePs2Voltage5vCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 19),
    _AlHardwarePs2Voltage5vCount_Type()
)
alHardwarePs2Voltage5vCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5vCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5vCount.setDescription("The number of alarm events for PS2 5v voltage.")
_AlHardwarePs2Voltage5vTime_Type = TimeTicks
_AlHardwarePs2Voltage5vTime_Object = MibScalar
alHardwarePs2Voltage5vTime = _AlHardwarePs2Voltage5vTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 20),
    _AlHardwarePs2Voltage5vTime_Type()
)
alHardwarePs2Voltage5vTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5vTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Voltage5vTime.setDescription("The sysUptime at the time of the last change of alarm status for PS2 5v voltage.")
_AlHardwareBoardVoltage3v_Type = Gauge32
_AlHardwareBoardVoltage3v_Object = MibScalar
alHardwareBoardVoltage3v = _AlHardwareBoardVoltage3v_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 21),
    _AlHardwareBoardVoltage3v_Type()
)
alHardwareBoardVoltage3v.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3v.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3v.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3v.setDescription("The current 3V voltage of the mainboard in centivolts.")
_AlHardwareBoardVoltage3vAlarm_Type = TruthValue
_AlHardwareBoardVoltage3vAlarm_Object = MibScalar
alHardwareBoardVoltage3vAlarm = _AlHardwareBoardVoltage3vAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 22),
    _AlHardwareBoardVoltage3vAlarm_Type()
)
alHardwareBoardVoltage3vAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3vAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3vAlarm.setDescription("The alarm status for the mainboard 3v voltage. This alarm will fired when the 3v mainboard voltage is detected out of configured range.")
_AlHardwareBoardVoltage3vCount_Type = Counter32
_AlHardwareBoardVoltage3vCount_Object = MibScalar
alHardwareBoardVoltage3vCount = _AlHardwareBoardVoltage3vCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 23),
    _AlHardwareBoardVoltage3vCount_Type()
)
alHardwareBoardVoltage3vCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3vCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3vCount.setDescription("The number of alarm events for the mainboard 3v voltage.")
_AlHardwareBoardVoltage3vTime_Type = TimeTicks
_AlHardwareBoardVoltage3vTime_Object = MibScalar
alHardwareBoardVoltage3vTime = _AlHardwareBoardVoltage3vTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 24),
    _AlHardwareBoardVoltage3vTime_Type()
)
alHardwareBoardVoltage3vTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3vTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage3vTime.setDescription("The sysUptime at the time of the last change of alarm status for the mainboard 3v voltage.")
_AlHardwareBoardVoltage5v_Type = Gauge32
_AlHardwareBoardVoltage5v_Object = MibScalar
alHardwareBoardVoltage5v = _AlHardwareBoardVoltage5v_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 25),
    _AlHardwareBoardVoltage5v_Type()
)
alHardwareBoardVoltage5v.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5v.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5v.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5v.setDescription("The current 5V voltage of the mainboard in centivolts.")
_AlHardwareBoardVoltage5vAlarm_Type = TruthValue
_AlHardwareBoardVoltage5vAlarm_Object = MibScalar
alHardwareBoardVoltage5vAlarm = _AlHardwareBoardVoltage5vAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 26),
    _AlHardwareBoardVoltage5vAlarm_Type()
)
alHardwareBoardVoltage5vAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5vAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5vAlarm.setDescription("The alarm status for the mainboard 5v voltage. This alarm will fired when the 5v mainboard voltage is detected out of configured range.")
_AlHardwareBoardVoltage5vCount_Type = Counter32
_AlHardwareBoardVoltage5vCount_Object = MibScalar
alHardwareBoardVoltage5vCount = _AlHardwareBoardVoltage5vCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 27),
    _AlHardwareBoardVoltage5vCount_Type()
)
alHardwareBoardVoltage5vCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5vCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5vCount.setDescription("The number of alarm events for the mainboard 5v voltage.")
_AlHardwareBoardVoltage5vTime_Type = TimeTicks
_AlHardwareBoardVoltage5vTime_Object = MibScalar
alHardwareBoardVoltage5vTime = _AlHardwareBoardVoltage5vTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 28),
    _AlHardwareBoardVoltage5vTime_Type()
)
alHardwareBoardVoltage5vTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5vTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareBoardVoltage5vTime.setDescription("The sysUptime at the time of the last change of alarm status for the mainboard 5v voltage.")


class _AlHardwareCpuTemp_Type(Integer32):
    """Custom type alHardwareCpuTemp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-40, 120),
    )


_AlHardwareCpuTemp_Type.__name__ = "Integer32"
_AlHardwareCpuTemp_Object = MibScalar
alHardwareCpuTemp = _AlHardwareCpuTemp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 29),
    _AlHardwareCpuTemp_Type()
)
alHardwareCpuTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuTemp.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuTemp.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    alHardwareCpuTemp.setDescription("The current CPU temperature in degrees C.")
_AlHardwareCpuTempAlarm_Type = TruthValue
_AlHardwareCpuTempAlarm_Object = MibScalar
alHardwareCpuTempAlarm = _AlHardwareCpuTempAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 30),
    _AlHardwareCpuTempAlarm_Type()
)
alHardwareCpuTempAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuTempAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuTempAlarm.setDescription("The alarm status for the CPU temperature. This alarm will fired when the CPU temperature is detected out of configured range.")
_AlHardwareCpuTempCount_Type = Counter32
_AlHardwareCpuTempCount_Object = MibScalar
alHardwareCpuTempCount = _AlHardwareCpuTempCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 31),
    _AlHardwareCpuTempCount_Type()
)
alHardwareCpuTempCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuTempCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuTempCount.setDescription("The number of alarm events for the CPU temperature.")
_AlHardwareCpuTempTime_Type = TimeTicks
_AlHardwareCpuTempTime_Object = MibScalar
alHardwareCpuTempTime = _AlHardwareCpuTempTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 32),
    _AlHardwareCpuTempTime_Type()
)
alHardwareCpuTempTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuTempTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuTempTime.setDescription("The sysUptime at the time of the last change of alarm status for the CPU temperature.")


class _AlHardwareCageTemp_Type(Integer32):
    """Custom type alHardwareCageTemp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-40, 120),
    )


_AlHardwareCageTemp_Type.__name__ = "Integer32"
_AlHardwareCageTemp_Object = MibScalar
alHardwareCageTemp = _AlHardwareCageTemp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 33),
    _AlHardwareCageTemp_Type()
)
alHardwareCageTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCageTemp.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCageTemp.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    alHardwareCageTemp.setDescription("The current cage temperature in degrees C.")
_AlHardwareCageTempAlarm_Type = TruthValue
_AlHardwareCageTempAlarm_Object = MibScalar
alHardwareCageTempAlarm = _AlHardwareCageTempAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 34),
    _AlHardwareCageTempAlarm_Type()
)
alHardwareCageTempAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCageTempAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCageTempAlarm.setDescription("The alarm status for the cage temperature. This alarm will fired when the cage temperature is detected out of configured range.")
_AlHardwareCageTempCount_Type = Counter32
_AlHardwareCageTempCount_Object = MibScalar
alHardwareCageTempCount = _AlHardwareCageTempCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 35),
    _AlHardwareCageTempCount_Type()
)
alHardwareCageTempCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCageTempCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCageTempCount.setDescription("The number of alarm events for the cage temperature.")
_AlHardwareCageTempTime_Type = TimeTicks
_AlHardwareCageTempTime_Object = MibScalar
alHardwareCageTempTime = _AlHardwareCageTempTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 36),
    _AlHardwareCageTempTime_Type()
)
alHardwareCageTempTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCageTempTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCageTempTime.setDescription("The sysUptime at the time of the last change of alarm status for the cage temperature.")
_AlHardwareFan1Rpm_Type = Gauge32
_AlHardwareFan1Rpm_Object = MibScalar
alHardwareFan1Rpm = _AlHardwareFan1Rpm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 37),
    _AlHardwareFan1Rpm_Type()
)
alHardwareFan1Rpm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan1Rpm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan1Rpm.setUnits("RPM")
if mibBuilder.loadTexts:
    alHardwareFan1Rpm.setDescription("The current speed of fan 1 in RPM.")
_AlHardwareFan1RpmAlarm_Type = TruthValue
_AlHardwareFan1RpmAlarm_Object = MibScalar
alHardwareFan1RpmAlarm = _AlHardwareFan1RpmAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 38),
    _AlHardwareFan1RpmAlarm_Type()
)
alHardwareFan1RpmAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan1RpmAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan1RpmAlarm.setDescription("The alarm status for fan 1 RPM. This alarm will fired when fan 1 RPM is detected out of configured range.")
_AlHardwareFan1RpmCount_Type = Counter32
_AlHardwareFan1RpmCount_Object = MibScalar
alHardwareFan1RpmCount = _AlHardwareFan1RpmCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 39),
    _AlHardwareFan1RpmCount_Type()
)
alHardwareFan1RpmCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan1RpmCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan1RpmCount.setDescription("The number of alarm events for fan 1 RPM.")
_AlHardwareFan1RpmTime_Type = TimeTicks
_AlHardwareFan1RpmTime_Object = MibScalar
alHardwareFan1RpmTime = _AlHardwareFan1RpmTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 40),
    _AlHardwareFan1RpmTime_Type()
)
alHardwareFan1RpmTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan1RpmTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan1RpmTime.setDescription("The sysUptime at the time of the last change of alarm status for fan 1 RPM.")
_AlHardwareFan2Rpm_Type = Gauge32
_AlHardwareFan2Rpm_Object = MibScalar
alHardwareFan2Rpm = _AlHardwareFan2Rpm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 41),
    _AlHardwareFan2Rpm_Type()
)
alHardwareFan2Rpm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan2Rpm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan2Rpm.setUnits("RPM")
if mibBuilder.loadTexts:
    alHardwareFan2Rpm.setDescription("The current speed of fan 2 in RPM.")
_AlHardwareFan2RpmAlarm_Type = TruthValue
_AlHardwareFan2RpmAlarm_Object = MibScalar
alHardwareFan2RpmAlarm = _AlHardwareFan2RpmAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 42),
    _AlHardwareFan2RpmAlarm_Type()
)
alHardwareFan2RpmAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan2RpmAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan2RpmAlarm.setDescription("The alarm status for fan 2 RPM. This alarm will fired when fan 2 RPM is detected out of configured range.")
_AlHardwareFan2RpmCount_Type = Counter32
_AlHardwareFan2RpmCount_Object = MibScalar
alHardwareFan2RpmCount = _AlHardwareFan2RpmCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 43),
    _AlHardwareFan2RpmCount_Type()
)
alHardwareFan2RpmCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan2RpmCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan2RpmCount.setDescription("The number of alarm events for fan 2 RPM.")
_AlHardwareFan2RpmTime_Type = TimeTicks
_AlHardwareFan2RpmTime_Object = MibScalar
alHardwareFan2RpmTime = _AlHardwareFan2RpmTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 44),
    _AlHardwareFan2RpmTime_Type()
)
alHardwareFan2RpmTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan2RpmTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan2RpmTime.setDescription("The sysUptime at the time of the last change of alarm status for fan 2 RPM.")
_AlHardwareFan3Rpm_Type = Gauge32
_AlHardwareFan3Rpm_Object = MibScalar
alHardwareFan3Rpm = _AlHardwareFan3Rpm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 45),
    _AlHardwareFan3Rpm_Type()
)
alHardwareFan3Rpm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan3Rpm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan3Rpm.setUnits("RPM")
if mibBuilder.loadTexts:
    alHardwareFan3Rpm.setDescription("The current speed of fan 3 in RPM.")
_AlHardwareFan3RpmAlarm_Type = TruthValue
_AlHardwareFan3RpmAlarm_Object = MibScalar
alHardwareFan3RpmAlarm = _AlHardwareFan3RpmAlarm_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 46),
    _AlHardwareFan3RpmAlarm_Type()
)
alHardwareFan3RpmAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan3RpmAlarm.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan3RpmAlarm.setDescription("The alarm status for fan 3 RPM. This alarm will fired when fan 3 RPM is detected out of configured range.")
_AlHardwareFan3RpmCount_Type = Counter32
_AlHardwareFan3RpmCount_Object = MibScalar
alHardwareFan3RpmCount = _AlHardwareFan3RpmCount_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 47),
    _AlHardwareFan3RpmCount_Type()
)
alHardwareFan3RpmCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan3RpmCount.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan3RpmCount.setDescription("The number of alarm events for fan 3 RPM.")
_AlHardwareFan3RpmTime_Type = TimeTicks
_AlHardwareFan3RpmTime_Object = MibScalar
alHardwareFan3RpmTime = _AlHardwareFan3RpmTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 48),
    _AlHardwareFan3RpmTime_Type()
)
alHardwareFan3RpmTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareFan3RpmTime.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareFan3RpmTime.setDescription("The sysUptime at the time of the last change of alarm status for fan 3 RPM.")


class _AlHardwarePs1Type_Type(Integer32):
    """Custom type alHardwarePs1Type based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ac", 2))
    )


_AlHardwarePs1Type_Type.__name__ = "Integer32"
_AlHardwarePs1Type_Object = MibScalar
alHardwarePs1Type = _AlHardwarePs1Type_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 49),
    _AlHardwarePs1Type_Type()
)
alHardwarePs1Type.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs1Type.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs1Type.setDescription("The type of power supply for Power Supply slot 1.")


class _AlHardwarePs2Type_Type(Integer32):
    """Custom type alHardwarePs2Type based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ac", 2))
    )


_AlHardwarePs2Type_Type.__name__ = "Integer32"
_AlHardwarePs2Type_Object = MibScalar
alHardwarePs2Type = _AlHardwarePs2Type_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 50),
    _AlHardwarePs2Type_Type()
)
alHardwarePs2Type.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwarePs2Type.setStatus("current")
if mibBuilder.loadTexts:
    alHardwarePs2Type.setDescription("The type of power supply for Power Supply slot 2.")
_AlHardwareSlot1Card_Type = ConcentratorCard
_AlHardwareSlot1Card_Object = MibScalar
alHardwareSlot1Card = _AlHardwareSlot1Card_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 51),
    _AlHardwareSlot1Card_Type()
)
alHardwareSlot1Card.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot1Card.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot1Card.setDescription("The type of card in slot 1.")
_AlHardwareSlot2Card_Type = ConcentratorCard
_AlHardwareSlot2Card_Object = MibScalar
alHardwareSlot2Card = _AlHardwareSlot2Card_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 52),
    _AlHardwareSlot2Card_Type()
)
alHardwareSlot2Card.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot2Card.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot2Card.setDescription("The type of card in slot 2.")
_AlHardwareSlot3Card_Type = ConcentratorCard
_AlHardwareSlot3Card_Object = MibScalar
alHardwareSlot3Card = _AlHardwareSlot3Card_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 53),
    _AlHardwareSlot3Card_Type()
)
alHardwareSlot3Card.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot3Card.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot3Card.setDescription("The type of card in slot 3.")
_AlHardwareSlot4Card_Type = ConcentratorCard
_AlHardwareSlot4Card_Object = MibScalar
alHardwareSlot4Card = _AlHardwareSlot4Card_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 54),
    _AlHardwareSlot4Card_Type()
)
alHardwareSlot4Card.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot4Card.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot4Card.setDescription("The type of card in slot 4.")
_AlHardwareSlot1Operational_Type = TruthValue
_AlHardwareSlot1Operational_Object = MibScalar
alHardwareSlot1Operational = _AlHardwareSlot1Operational_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 55),
    _AlHardwareSlot1Operational_Type()
)
alHardwareSlot1Operational.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot1Operational.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot1Operational.setDescription("The operational status of card in slot 1.")
_AlHardwareSlot2Operational_Type = TruthValue
_AlHardwareSlot2Operational_Object = MibScalar
alHardwareSlot2Operational = _AlHardwareSlot2Operational_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 56),
    _AlHardwareSlot2Operational_Type()
)
alHardwareSlot2Operational.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot2Operational.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot2Operational.setDescription("The operational status of card in slot 2.")
_AlHardwareSlot3Operational_Type = TruthValue
_AlHardwareSlot3Operational_Object = MibScalar
alHardwareSlot3Operational = _AlHardwareSlot3Operational_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 57),
    _AlHardwareSlot3Operational_Type()
)
alHardwareSlot3Operational.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot3Operational.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot3Operational.setDescription("The operational status of card in slot 3.")
_AlHardwareSlot4Operational_Type = TruthValue
_AlHardwareSlot4Operational_Object = MibScalar
alHardwareSlot4Operational = _AlHardwareSlot4Operational_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 58),
    _AlHardwareSlot4Operational_Type()
)
alHardwareSlot4Operational.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSlot4Operational.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSlot4Operational.setDescription("The operational status of card in slot 4.")
_AlHardwareRamSize_Type = Unsigned32
_AlHardwareRamSize_Object = MibScalar
alHardwareRamSize = _AlHardwareRamSize_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 59),
    _AlHardwareRamSize_Type()
)
alHardwareRamSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareRamSize.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareRamSize.setUnits("MB")
if mibBuilder.loadTexts:
    alHardwareRamSize.setDescription("The amount of memory, in MB on the concentrator.")
_AlHardwareChassis_Type = ConcentratorType
_AlHardwareChassis_Object = MibScalar
alHardwareChassis = _AlHardwareChassis_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 60),
    _AlHardwareChassis_Type()
)
alHardwareChassis.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareChassis.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareChassis.setDescription("The type of VPN Concentrator this is.")
_AlHardwareCpuVoltageNominal_Type = Gauge32
_AlHardwareCpuVoltageNominal_Object = MibScalar
alHardwareCpuVoltageNominal = _AlHardwareCpuVoltageNominal_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 61),
    _AlHardwareCpuVoltageNominal_Type()
)
alHardwareCpuVoltageNominal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageNominal.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageNominal.setUnits("centivolts")
if mibBuilder.loadTexts:
    alHardwareCpuVoltageNominal.setDescription("The nominal CPU voltage in centivolts for the concentrator.")
_AlHardwareClientEthPrivSwitch_Type = TruthValue
_AlHardwareClientEthPrivSwitch_Object = MibScalar
alHardwareClientEthPrivSwitch = _AlHardwareClientEthPrivSwitch_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 62),
    _AlHardwareClientEthPrivSwitch_Type()
)
alHardwareClientEthPrivSwitch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareClientEthPrivSwitch.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareClientEthPrivSwitch.setDescription("Whether or not the 3002 Hardware Client has an Ethernet Switch for the private interface.")
_AlHardwareSerialNumber_Type = DisplayString
_AlHardwareSerialNumber_Object = MibScalar
alHardwareSerialNumber = _AlHardwareSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 22, 1, 63),
    _AlHardwareSerialNumber_Type()
)
alHardwareSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alHardwareSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    alHardwareSerialNumber.setDescription("Unit serial number.")

# Managed Objects groups

altigaHardwareStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 22, 2)
)
altigaHardwareStatsGroup.setObjects(
      *(("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuVoltage"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuVoltageAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuVoltageCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuVoltageTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage3v"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage3vAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage3vCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage3vTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage5v"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage5vAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage5vCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Voltage5vTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage3v"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage3vAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage3vCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage3vTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage5v"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage5vAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage5vCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Voltage5vTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage3v"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage3vAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage3vCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage3vTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage5v"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage5vAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage5vCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareBoardVoltage5vTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuTemp"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuTempAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuTempCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuTempTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCageTemp"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCageTempAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCageTempCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCageTempTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan1Rpm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan1RpmAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan1RpmCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan1RpmTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan2Rpm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan2RpmAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan2RpmCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan2RpmTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan3Rpm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan3RpmAlarm"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan3RpmCount"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareFan3RpmTime"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs1Type"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwarePs2Type"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot1Card"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot2Card"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot3Card"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot4Card"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot1Operational"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot2Operational"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot3Operational"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSlot4Operational"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareRamSize"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareChassis"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareCpuVoltageNominal"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareClientEthPrivSwitch"),
        ("ALTIGA-HARDWARE-STATS-MIB", "alHardwareSerialNumber"))
)
if mibBuilder.loadTexts:
    altigaHardwareStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaHardwareStatsGroup.setDescription("The objects for Hardware statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaHardwareStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 27, 2, 1, 1, 1)
)
altigaHardwareStatsMibCompliance.setObjects(
    ("ALTIGA-HARDWARE-STATS-MIB", "altigaHardwareStatsGroup")
)
if mibBuilder.loadTexts:
    altigaHardwareStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaHardwareStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga Hardware Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-HARDWARE-STATS-MIB",
    **{"ConcentratorCard": ConcentratorCard,
       "ConcentratorType": ConcentratorType,
       "altigaHardwareStatsMibModule": altigaHardwareStatsMibModule,
       "altigaHardwareStatsMibConformance": altigaHardwareStatsMibConformance,
       "altigaHardwareStatsMibCompliances": altigaHardwareStatsMibCompliances,
       "altigaHardwareStatsMibCompliance": altigaHardwareStatsMibCompliance,
       "altigaHardwareStatsGroup": altigaHardwareStatsGroup,
       "alStatsHardwareGlobal": alStatsHardwareGlobal,
       "alHardwareCpuVoltage": alHardwareCpuVoltage,
       "alHardwareCpuVoltageAlarm": alHardwareCpuVoltageAlarm,
       "alHardwareCpuVoltageCount": alHardwareCpuVoltageCount,
       "alHardwareCpuVoltageTime": alHardwareCpuVoltageTime,
       "alHardwarePs1Voltage3v": alHardwarePs1Voltage3v,
       "alHardwarePs1Voltage3vAlarm": alHardwarePs1Voltage3vAlarm,
       "alHardwarePs1Voltage3vCount": alHardwarePs1Voltage3vCount,
       "alHardwarePs1Voltage3vTime": alHardwarePs1Voltage3vTime,
       "alHardwarePs1Voltage5v": alHardwarePs1Voltage5v,
       "alHardwarePs1Voltage5vAlarm": alHardwarePs1Voltage5vAlarm,
       "alHardwarePs1Voltage5vCount": alHardwarePs1Voltage5vCount,
       "alHardwarePs1Voltage5vTime": alHardwarePs1Voltage5vTime,
       "alHardwarePs2Voltage3v": alHardwarePs2Voltage3v,
       "alHardwarePs2Voltage3vAlarm": alHardwarePs2Voltage3vAlarm,
       "alHardwarePs2Voltage3vCount": alHardwarePs2Voltage3vCount,
       "alHardwarePs2Voltage3vTime": alHardwarePs2Voltage3vTime,
       "alHardwarePs2Voltage5v": alHardwarePs2Voltage5v,
       "alHardwarePs2Voltage5vAlarm": alHardwarePs2Voltage5vAlarm,
       "alHardwarePs2Voltage5vCount": alHardwarePs2Voltage5vCount,
       "alHardwarePs2Voltage5vTime": alHardwarePs2Voltage5vTime,
       "alHardwareBoardVoltage3v": alHardwareBoardVoltage3v,
       "alHardwareBoardVoltage3vAlarm": alHardwareBoardVoltage3vAlarm,
       "alHardwareBoardVoltage3vCount": alHardwareBoardVoltage3vCount,
       "alHardwareBoardVoltage3vTime": alHardwareBoardVoltage3vTime,
       "alHardwareBoardVoltage5v": alHardwareBoardVoltage5v,
       "alHardwareBoardVoltage5vAlarm": alHardwareBoardVoltage5vAlarm,
       "alHardwareBoardVoltage5vCount": alHardwareBoardVoltage5vCount,
       "alHardwareBoardVoltage5vTime": alHardwareBoardVoltage5vTime,
       "alHardwareCpuTemp": alHardwareCpuTemp,
       "alHardwareCpuTempAlarm": alHardwareCpuTempAlarm,
       "alHardwareCpuTempCount": alHardwareCpuTempCount,
       "alHardwareCpuTempTime": alHardwareCpuTempTime,
       "alHardwareCageTemp": alHardwareCageTemp,
       "alHardwareCageTempAlarm": alHardwareCageTempAlarm,
       "alHardwareCageTempCount": alHardwareCageTempCount,
       "alHardwareCageTempTime": alHardwareCageTempTime,
       "alHardwareFan1Rpm": alHardwareFan1Rpm,
       "alHardwareFan1RpmAlarm": alHardwareFan1RpmAlarm,
       "alHardwareFan1RpmCount": alHardwareFan1RpmCount,
       "alHardwareFan1RpmTime": alHardwareFan1RpmTime,
       "alHardwareFan2Rpm": alHardwareFan2Rpm,
       "alHardwareFan2RpmAlarm": alHardwareFan2RpmAlarm,
       "alHardwareFan2RpmCount": alHardwareFan2RpmCount,
       "alHardwareFan2RpmTime": alHardwareFan2RpmTime,
       "alHardwareFan3Rpm": alHardwareFan3Rpm,
       "alHardwareFan3RpmAlarm": alHardwareFan3RpmAlarm,
       "alHardwareFan3RpmCount": alHardwareFan3RpmCount,
       "alHardwareFan3RpmTime": alHardwareFan3RpmTime,
       "alHardwarePs1Type": alHardwarePs1Type,
       "alHardwarePs2Type": alHardwarePs2Type,
       "alHardwareSlot1Card": alHardwareSlot1Card,
       "alHardwareSlot2Card": alHardwareSlot2Card,
       "alHardwareSlot3Card": alHardwareSlot3Card,
       "alHardwareSlot4Card": alHardwareSlot4Card,
       "alHardwareSlot1Operational": alHardwareSlot1Operational,
       "alHardwareSlot2Operational": alHardwareSlot2Operational,
       "alHardwareSlot3Operational": alHardwareSlot3Operational,
       "alHardwareSlot4Operational": alHardwareSlot4Operational,
       "alHardwareRamSize": alHardwareRamSize,
       "alHardwareChassis": alHardwareChassis,
       "alHardwareCpuVoltageNominal": alHardwareCpuVoltageNominal,
       "alHardwareClientEthPrivSwitch": alHardwareClientEthPrivSwitch,
       "alHardwareSerialNumber": alHardwareSerialNumber}
)
