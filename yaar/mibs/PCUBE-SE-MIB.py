# SNMP MIB module (PCUBE-SE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PCUBE-SE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:52 2026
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

(pcubeModules,
 pcubeWorkgroup) = mibBuilder.importSymbols(
    "PCUBE-SMI",
    "pcubeModules",
    "pcubeWorkgroup")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

pcubeSeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3)
)
if mibBuilder.loadTexts:
    pcubeSeMIB.setRevisions(
        ("2006-11-07 00:00",
         "2006-05-10 00:00",
         "2006-02-12 00:00",
         "2005-08-16 00:00",
         "2004-12-12 00:00",
         "2004-07-01 00:00",
         "2003-07-02 00:00",
         "2003-01-05 00:00")
    )
if mibBuilder.loadTexts:
    pcubeSeMIB.setLastUpdated("200611070000Z")
if mibBuilder.loadTexts:
    pcubeSeMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    pcubeSeMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sce@cisco.com")
if mibBuilder.loadTexts:
    pcubeSeMIB.setDescription("Main SNMP MIB for Cisco's SCE OS products such as SCE2000 and SE100. This MIB provides configuration and runtime status for chassis, control modules, and line modules on the SCOS systems.")


# Types definitions


# TEXTUAL-CONVENTIONS



class LinkModeType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("bypass", 2),
          ("forwarding", 3),
          ("cutoff", 4),
          ("sniffing", 5))
    )

    if mibBuilder.loadTexts:
        description = "The various modes of a link."


# MIB Managed Objects in the order of their OIDs

_PcubeSeConformance_ObjectIdentity = ObjectIdentity
pcubeSeConformance = _PcubeSeConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1)
)
_PcubeSeGroups_ObjectIdentity = ObjectIdentity
pcubeSeGroups = _PcubeSeGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1)
)
_PcubeSeCompliances_ObjectIdentity = ObjectIdentity
pcubeSeCompliances = _PcubeSeCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 2)
)
_PcubeSeEvents_ObjectIdentity = ObjectIdentity
pcubeSeEvents = _PcubeSeEvents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0)
)
_PcubeSeEventGenericString1_Type = SnmpAdminString
_PcubeSeEventGenericString1_Object = MibScalar
pcubeSeEventGenericString1 = _PcubeSeEventGenericString1_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 23),
    _PcubeSeEventGenericString1_Type()
)
pcubeSeEventGenericString1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pcubeSeEventGenericString1.setStatus("current")
if mibBuilder.loadTexts:
    pcubeSeEventGenericString1.setDescription("Temporary string used for traps. Always returns an empty string.")
_PcubeSeEventGenericString2_Type = SnmpAdminString
_PcubeSeEventGenericString2_Object = MibScalar
pcubeSeEventGenericString2 = _PcubeSeEventGenericString2_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 24),
    _PcubeSeEventGenericString2_Type()
)
pcubeSeEventGenericString2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pcubeSeEventGenericString2.setStatus("current")
if mibBuilder.loadTexts:
    pcubeSeEventGenericString2.setDescription("Temporary string used for traps. Always returns an empty string.")


class _PullRequestNumber_Type(Integer32):
    """Custom type pullRequestNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PullRequestNumber_Type.__name__ = "Integer32"
_PullRequestNumber_Object = MibScalar
pullRequestNumber = _PullRequestNumber_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 46),
    _PullRequestNumber_Type()
)
pullRequestNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pullRequestNumber.setStatus("current")
if mibBuilder.loadTexts:
    pullRequestNumber.setDescription("Used only for traps to signify the number of pull requests issued so far for the anonymous subscriber given in the pullRequestRetryFailedTrap containing notification. A direct get will always returns 0.")
_PcubeSEObjs_ObjectIdentity = ObjectIdentity
pcubeSEObjs = _PcubeSEObjs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1)
)
_SystemGrp_ObjectIdentity = ObjectIdentity
systemGrp = _SystemGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 1)
)


class _SysOperationalStatus_Type(Integer32):
    """Custom type sysOperationalStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("boot", 2),
          ("operational", 3),
          ("warning", 4),
          ("failure", 5))
    )


_SysOperationalStatus_Type.__name__ = "Integer32"
_SysOperationalStatus_Object = MibScalar
sysOperationalStatus = _SysOperationalStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 1, 1),
    _SysOperationalStatus_Type()
)
sysOperationalStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysOperationalStatus.setStatus("current")
if mibBuilder.loadTexts:
    sysOperationalStatus.setDescription("Indicates the operational status of the system.")


class _SysFailureRecovery_Type(Integer32):
    """Custom type sysFailureRecovery based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("operational", 2),
          ("nonOperational", 3))
    )


_SysFailureRecovery_Type.__name__ = "Integer32"
_SysFailureRecovery_Object = MibScalar
sysFailureRecovery = _SysFailureRecovery_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 1, 2),
    _SysFailureRecovery_Type()
)
sysFailureRecovery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysFailureRecovery.setStatus("current")
if mibBuilder.loadTexts:
    sysFailureRecovery.setDescription("Indicates if the system should enter a Failure mode after abnormal boot.")
_SysVersion_Type = SnmpAdminString
_SysVersion_Object = MibScalar
sysVersion = _SysVersion_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 1, 3),
    _SysVersion_Type()
)
sysVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    sysVersion.setStatus("current")
if mibBuilder.loadTexts:
    sysVersion.setDescription("The system version.")
_PchassisGrp_ObjectIdentity = ObjectIdentity
pchassisGrp = _PchassisGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2)
)


class _PchassisSysType_Type(Integer32):
    """Custom type pchassisSysType based on Integer32"""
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
        *(("other", 1),
          ("sce1000", 2),
          ("se100", 3),
          ("sce2000", 4))
    )


_PchassisSysType_Type.__name__ = "Integer32"
_PchassisSysType_Object = MibScalar
pchassisSysType = _PchassisSysType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 1),
    _PchassisSysType_Type()
)
pchassisSysType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisSysType.setStatus("current")
if mibBuilder.loadTexts:
    pchassisSysType.setDescription("The chassis system type.")


class _PchassisPowerSupplyAlarm_Type(Integer32):
    """Custom type pchassisPowerSupplyAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("off", 2),
          ("on", 3))
    )


_PchassisPowerSupplyAlarm_Type.__name__ = "Integer32"
_PchassisPowerSupplyAlarm_Object = MibScalar
pchassisPowerSupplyAlarm = _PchassisPowerSupplyAlarm_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 2),
    _PchassisPowerSupplyAlarm_Type()
)
pchassisPowerSupplyAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisPowerSupplyAlarm.setStatus("current")
if mibBuilder.loadTexts:
    pchassisPowerSupplyAlarm.setDescription("Indicates if the power supply to the chassis is normal. If the status is not 'ok' it means that one or more power supplies are not functional.")


class _PchassisFansAlarm_Type(Integer32):
    """Custom type pchassisFansAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("off", 2),
          ("on", 3))
    )


_PchassisFansAlarm_Type.__name__ = "Integer32"
_PchassisFansAlarm_Object = MibScalar
pchassisFansAlarm = _PchassisFansAlarm_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 3),
    _PchassisFansAlarm_Type()
)
pchassisFansAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisFansAlarm.setStatus("current")
if mibBuilder.loadTexts:
    pchassisFansAlarm.setDescription("Indicates if all the fans on the chassis are functional.")


class _PchassisTempAlarm_Type(Integer32):
    """Custom type pchassisTempAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("off", 2),
          ("on", 3))
    )


_PchassisTempAlarm_Type.__name__ = "Integer32"
_PchassisTempAlarm_Object = MibScalar
pchassisTempAlarm = _PchassisTempAlarm_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 4),
    _PchassisTempAlarm_Type()
)
pchassisTempAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisTempAlarm.setStatus("current")
if mibBuilder.loadTexts:
    pchassisTempAlarm.setDescription("The chassis temperature alarm status.")


class _PchassisVoltageAlarm_Type(Integer32):
    """Custom type pchassisVoltageAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("off", 2),
          ("on", 3))
    )


_PchassisVoltageAlarm_Type.__name__ = "Integer32"
_PchassisVoltageAlarm_Object = MibScalar
pchassisVoltageAlarm = _PchassisVoltageAlarm_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 5),
    _PchassisVoltageAlarm_Type()
)
pchassisVoltageAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisVoltageAlarm.setStatus("current")
if mibBuilder.loadTexts:
    pchassisVoltageAlarm.setDescription("The chassis internal voltage alarm status. If the alarm is 'on' it indicates that the voltage level of one or more HW units is not in the normal range.")


class _PchassisNumSlots_Type(Integer32):
    """Custom type pchassisNumSlots based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PchassisNumSlots_Type.__name__ = "Integer32"
_PchassisNumSlots_Object = MibScalar
pchassisNumSlots = _PchassisNumSlots_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 6),
    _PchassisNumSlots_Type()
)
pchassisNumSlots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisNumSlots.setStatus("current")
if mibBuilder.loadTexts:
    pchassisNumSlots.setDescription("Indicates the number of slots in the chassis available for plug-in modules. This number counts slots that are already occupied as well as empty slots.")


class _PchassisSlotConfig_Type(Integer32):
    """Custom type pchassisSlotConfig based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_PchassisSlotConfig_Type.__name__ = "Integer32"
_PchassisSlotConfig_Object = MibScalar
pchassisSlotConfig = _PchassisSlotConfig_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 7),
    _PchassisSlotConfig_Type()
)
pchassisSlotConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisSlotConfig.setStatus("current")
if mibBuilder.loadTexts:
    pchassisSlotConfig.setDescription("An indication of which slots in the chassis have modules inserted. This is an integer value with bits set to indicate configured modules. It can be interpreted as a sum of f(x) as x goes from 1 to the number of slots, where f(x) = 0 for no module inserted and f(x) = exp(2, x-1) for a module inserted.")


class _PchassisPsuType_Type(Integer32):
    """Custom type pchassisPsuType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("ac", 2),
          ("dc", 3))
    )


_PchassisPsuType_Type.__name__ = "Integer32"
_PchassisPsuType_Object = MibScalar
pchassisPsuType = _PchassisPsuType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 8),
    _PchassisPsuType_Type()
)
pchassisPsuType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisPsuType.setStatus("current")
if mibBuilder.loadTexts:
    pchassisPsuType.setDescription("Indicates the type of the power supplies.")


class _PchassisLineFeedAlarm_Type(Integer32):
    """Custom type pchassisLineFeedAlarm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("off", 2),
          ("on", 3))
    )


_PchassisLineFeedAlarm_Type.__name__ = "Integer32"
_PchassisLineFeedAlarm_Object = MibScalar
pchassisLineFeedAlarm = _PchassisLineFeedAlarm_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 2, 10),
    _PchassisLineFeedAlarm_Type()
)
pchassisLineFeedAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pchassisLineFeedAlarm.setStatus("current")
if mibBuilder.loadTexts:
    pchassisLineFeedAlarm.setDescription("Indicates if the line feed to the chassis is normal. If the status is not 'ok' it means that one or more line feeds are not connected or have no power.")
_PmoduleGrp_ObjectIdentity = ObjectIdentity
pmoduleGrp = _PmoduleGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3)
)
_PmoduleTable_Object = MibTable
pmoduleTable = _PmoduleTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1)
)
if mibBuilder.loadTexts:
    pmoduleTable.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleTable.setDescription("A list of module entries. The number of entries is the number of modules in the chassis.")
_PmoduleEntry_Object = MibTableRow
pmoduleEntry = _PmoduleEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1)
)
pmoduleEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
)
if mibBuilder.loadTexts:
    pmoduleEntry.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleEntry.setDescription("Entry containing information about one module in the chassis.")


class _PmoduleIndex_Type(Integer32):
    """Custom type pmoduleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PmoduleIndex_Type.__name__ = "Integer32"
_PmoduleIndex_Object = MibTableColumn
pmoduleIndex = _PmoduleIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 1),
    _PmoduleIndex_Type()
)
pmoduleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleIndex.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleIndex.setDescription("A unique value for each module within the chassis.")


class _PmoduleType_Type(Integer32):
    """Custom type pmoduleType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("gbe2Module", 2),
          ("fe2Module", 3),
          ("gbe4Module", 4),
          ("fe4Module", 5),
          ("oc124Module", 6),
          ("fe8Module", 7))
    )


_PmoduleType_Type.__name__ = "Integer32"
_PmoduleType_Object = MibTableColumn
pmoduleType = _PmoduleType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 2),
    _PmoduleType_Type()
)
pmoduleType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleType.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleType.setDescription("The type of module.")


class _PmoduleNumTrafficProcessors_Type(Integer32):
    """Custom type pmoduleNumTrafficProcessors based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PmoduleNumTrafficProcessors_Type.__name__ = "Integer32"
_PmoduleNumTrafficProcessors_Object = MibTableColumn
pmoduleNumTrafficProcessors = _PmoduleNumTrafficProcessors_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 3),
    _PmoduleNumTrafficProcessors_Type()
)
pmoduleNumTrafficProcessors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleNumTrafficProcessors.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleNumTrafficProcessors.setDescription("The number of traffic processors supported by this module.")


class _PmoduleSlotNum_Type(Integer32):
    """Custom type pmoduleSlotNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PmoduleSlotNum_Type.__name__ = "Integer32"
_PmoduleSlotNum_Object = MibTableColumn
pmoduleSlotNum = _PmoduleSlotNum_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 4),
    _PmoduleSlotNum_Type()
)
pmoduleSlotNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleSlotNum.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleSlotNum.setDescription("This value is determined by the chassis slot number where this module is located. Valid entries are 1 to the value of chassisNumSlots.")
_PmoduleHwVersion_Type = SnmpAdminString
_PmoduleHwVersion_Object = MibTableColumn
pmoduleHwVersion = _PmoduleHwVersion_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 5),
    _PmoduleHwVersion_Type()
)
pmoduleHwVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleHwVersion.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleHwVersion.setDescription("The hardware version of the module.")


class _PmoduleNumPorts_Type(Integer32):
    """Custom type pmoduleNumPorts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PmoduleNumPorts_Type.__name__ = "Integer32"
_PmoduleNumPorts_Object = MibTableColumn
pmoduleNumPorts = _PmoduleNumPorts_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 6),
    _PmoduleNumPorts_Type()
)
pmoduleNumPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleNumPorts.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleNumPorts.setDescription("The number of ports supported by this module.")


class _PmoduleNumLinks_Type(Integer32):
    """Custom type pmoduleNumLinks based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PmoduleNumLinks_Type.__name__ = "Integer32"
_PmoduleNumLinks_Object = MibTableColumn
pmoduleNumLinks = _PmoduleNumLinks_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 7),
    _PmoduleNumLinks_Type()
)
pmoduleNumLinks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleNumLinks.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleNumLinks.setDescription("The number of links carrying inband traffic that are supported by this module. Link is uniquely defined by the two ports that are at its end-points.")


class _PmoduleConnectionMode_Type(Integer32):
    """Custom type pmoduleConnectionMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("inline", 2),
          ("receiveOnly", 3),
          ("inlineCascade", 4),
          ("receiveOnlyCascade", 5))
    )


_PmoduleConnectionMode_Type.__name__ = "Integer32"
_PmoduleConnectionMode_Object = MibTableColumn
pmoduleConnectionMode = _PmoduleConnectionMode_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 8),
    _PmoduleConnectionMode_Type()
)
pmoduleConnectionMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleConnectionMode.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleConnectionMode.setDescription("Indicates the connection mode of a module.")
_PmoduleSerialNumber_Type = SnmpAdminString
_PmoduleSerialNumber_Object = MibTableColumn
pmoduleSerialNumber = _PmoduleSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 9),
    _PmoduleSerialNumber_Type()
)
pmoduleSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleSerialNumber.setDescription("Indicates the serial number of the module.")
_PmoduleUpStreamAttackFilteringTime_Type = TimeTicks
_PmoduleUpStreamAttackFilteringTime_Object = MibTableColumn
pmoduleUpStreamAttackFilteringTime = _PmoduleUpStreamAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 10),
    _PmoduleUpStreamAttackFilteringTime_Type()
)
pmoduleUpStreamAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleUpStreamAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleUpStreamAttackFilteringTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pmoduleUpStreamAttackFilteringTime.setDescription("Indicates the accumulated time which attack up-stream traffic was filtered.")
_PmoduleUpStreamLastAttackFilteringTime_Type = TimeTicks
_PmoduleUpStreamLastAttackFilteringTime_Object = MibTableColumn
pmoduleUpStreamLastAttackFilteringTime = _PmoduleUpStreamLastAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 11),
    _PmoduleUpStreamLastAttackFilteringTime_Type()
)
pmoduleUpStreamLastAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleUpStreamLastAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleUpStreamLastAttackFilteringTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pmoduleUpStreamLastAttackFilteringTime.setDescription("Indicates the time since the previous attack was filtered in the up-stream traffic.")
_PmoduleDownStreamAttackFilteringTime_Type = TimeTicks
_PmoduleDownStreamAttackFilteringTime_Object = MibTableColumn
pmoduleDownStreamAttackFilteringTime = _PmoduleDownStreamAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 12),
    _PmoduleDownStreamAttackFilteringTime_Type()
)
pmoduleDownStreamAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleDownStreamAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleDownStreamAttackFilteringTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pmoduleDownStreamAttackFilteringTime.setDescription("Indicates the accumulated time which attack down-stream traffic was filtered.")
_PmoduleDownStreamLastAttackFilteringTime_Type = TimeTicks
_PmoduleDownStreamLastAttackFilteringTime_Object = MibTableColumn
pmoduleDownStreamLastAttackFilteringTime = _PmoduleDownStreamLastAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 13),
    _PmoduleDownStreamLastAttackFilteringTime_Type()
)
pmoduleDownStreamLastAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleDownStreamLastAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleDownStreamLastAttackFilteringTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pmoduleDownStreamLastAttackFilteringTime.setDescription("Indicates the time since the previous attack was filtered in the down-stream traffic.")
_PmoduleAttackObjectsClearTime_Type = TimeTicks
_PmoduleAttackObjectsClearTime_Object = MibTableColumn
pmoduleAttackObjectsClearTime = _PmoduleAttackObjectsClearTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 14),
    _PmoduleAttackObjectsClearTime_Type()
)
pmoduleAttackObjectsClearTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pmoduleAttackObjectsClearTime.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleAttackObjectsClearTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    pmoduleAttackObjectsClearTime.setDescription("Indicates the time since the attack objects were cleared. Writing a 0 to this object causes the counters to be cleared.")


class _PmoduleAdminStatus_Type(Integer32):
    """Custom type pmoduleAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("primary", 2),
          ("secondary", 3))
    )


_PmoduleAdminStatus_Type.__name__ = "Integer32"
_PmoduleAdminStatus_Object = MibTableColumn
pmoduleAdminStatus = _PmoduleAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 15),
    _PmoduleAdminStatus_Type()
)
pmoduleAdminStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleAdminStatus.setDescription("Indicates configuration of a module in respect to whether the module should handle traffic.")


class _PmoduleOperStatus_Type(Integer32):
    """Custom type pmoduleOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2),
          ("standby", 3))
    )


_PmoduleOperStatus_Type.__name__ = "Integer32"
_PmoduleOperStatus_Object = MibTableColumn
pmoduleOperStatus = _PmoduleOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 3, 1, 1, 16),
    _PmoduleOperStatus_Type()
)
pmoduleOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pmoduleOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pmoduleOperStatus.setDescription("Indicates current module's role in respect to whether the module handles traffic.")
_LinkGrp_ObjectIdentity = ObjectIdentity
linkGrp = _LinkGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4)
)
_LinkTable_Object = MibTable
linkTable = _LinkTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1)
)
if mibBuilder.loadTexts:
    linkTable.setStatus("current")
if mibBuilder.loadTexts:
    linkTable.setDescription("The Link table provides information regarding the configuration and status of the links that pass through the SE and carry inband traffic. The number of entries in this table is determined by the number of modules in the chassis and the number of links on each module.")
_LinkEntry_Object = MibTableRow
linkEntry = _LinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1)
)
linkEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "linkModuleIndex"),
    (0, "PCUBE-SE-MIB", "linkIndex"),
)
if mibBuilder.loadTexts:
    linkEntry.setStatus("current")
if mibBuilder.loadTexts:
    linkEntry.setDescription("Entry containing information about the Link.")


class _LinkModuleIndex_Type(Integer32):
    """Custom type linkModuleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_LinkModuleIndex_Type.__name__ = "Integer32"
_LinkModuleIndex_Object = MibTableColumn
linkModuleIndex = _LinkModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 1),
    _LinkModuleIndex_Type()
)
linkModuleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    linkModuleIndex.setDescription("An index value that uniquely identifies the module where this link is located.")


class _LinkIndex_Type(Integer32):
    """Custom type linkIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_LinkIndex_Type.__name__ = "Integer32"
_LinkIndex_Object = MibTableColumn
linkIndex = _LinkIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 2),
    _LinkIndex_Type()
)
linkIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkIndex.setStatus("current")
if mibBuilder.loadTexts:
    linkIndex.setDescription("An index value that uniquely identifies this link within a module. Valid entries are 1 to the value of moduleNumLinks for this module.")
_LinkAdminModeOnActive_Type = LinkModeType
_LinkAdminModeOnActive_Object = MibTableColumn
linkAdminModeOnActive = _LinkAdminModeOnActive_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 3),
    _LinkAdminModeOnActive_Type()
)
linkAdminModeOnActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkAdminModeOnActive.setStatus("current")
if mibBuilder.loadTexts:
    linkAdminModeOnActive.setDescription("The desired mode of the link when the module's operating status is Active and the module is not in boot or failure. The possible modes are bypass, forwarding and sniffing. In bypass mode the traffic is forwarded from one port to the other using an internal splitter. In forwarding mode the traffic is forwarded through the internal hardware and software modules of the SE. In sniffing mode the traffic is passed in the same manner as in bypass mode, however a copy of the traffic is made and analyzed internally in the box.")
_LinkAdminModeOnFailure_Type = LinkModeType
_LinkAdminModeOnFailure_Object = MibTableColumn
linkAdminModeOnFailure = _LinkAdminModeOnFailure_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 4),
    _LinkAdminModeOnFailure_Type()
)
linkAdminModeOnFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkAdminModeOnFailure.setStatus("current")
if mibBuilder.loadTexts:
    linkAdminModeOnFailure.setDescription("The desired mode of the link when the system's operational status is Failure. The possible modes are Bypass and Cutoff. In Bypass mode the traffic is forwarded from one port to the other using an internal splitter. In Cutoff mode the traffic is dropped by the SE.")
_LinkOperMode_Type = LinkModeType
_LinkOperMode_Object = MibTableColumn
linkOperMode = _LinkOperMode_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 5),
    _LinkOperMode_Type()
)
linkOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkOperMode.setStatus("current")
if mibBuilder.loadTexts:
    linkOperMode.setDescription("The operational mode of the link. In Bypass mode the traffic is forwarded from one port to the other using an internal splitter. In Forwarding mode the traffic is forwarded through the internal software and hardware modules of the SCE. In Sniffing mode the traffic is forwarded in the same manner as in Bypass mode, however the traffic is passed through the internal software and hardware modules of the SCE for analyzing. in Cutoff mode the traffic is dropped by the SCE platform.")


class _LinkStatusReflectionEnable_Type(Integer32):
    """Custom type linkStatusReflectionEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_LinkStatusReflectionEnable_Type.__name__ = "Integer32"
_LinkStatusReflectionEnable_Object = MibTableColumn
linkStatusReflectionEnable = _LinkStatusReflectionEnable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 6),
    _LinkStatusReflectionEnable_Type()
)
linkStatusReflectionEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkStatusReflectionEnable.setStatus("current")
if mibBuilder.loadTexts:
    linkStatusReflectionEnable.setDescription("Indicates if failure of the physical link on one i/f should trigger the failure of the link on the other i/f.")


class _LinkSubscriberSidePortIndex_Type(Integer32):
    """Custom type linkSubscriberSidePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_LinkSubscriberSidePortIndex_Type.__name__ = "Integer32"
_LinkSubscriberSidePortIndex_Object = MibTableColumn
linkSubscriberSidePortIndex = _LinkSubscriberSidePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 7),
    _LinkSubscriberSidePortIndex_Type()
)
linkSubscriberSidePortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkSubscriberSidePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    linkSubscriberSidePortIndex.setDescription("An index value that uniquely identifies this link with its related port that is connected to the subscriber side.")


class _LinkNetworkSidePortIndex_Type(Integer32):
    """Custom type linkNetworkSidePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_LinkNetworkSidePortIndex_Type.__name__ = "Integer32"
_LinkNetworkSidePortIndex_Object = MibTableColumn
linkNetworkSidePortIndex = _LinkNetworkSidePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 4, 1, 1, 8),
    _LinkNetworkSidePortIndex_Type()
)
linkNetworkSidePortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkNetworkSidePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    linkNetworkSidePortIndex.setDescription("An index value that uniquely identifies this link with its related port that is connected to the network side.")
_DiskGrp_ObjectIdentity = ObjectIdentity
diskGrp = _DiskGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 5)
)


class _DiskNumUsedBytes_Type(Unsigned32):
    """Custom type diskNumUsedBytes based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DiskNumUsedBytes_Type.__name__ = "Unsigned32"
_DiskNumUsedBytes_Object = MibScalar
diskNumUsedBytes = _DiskNumUsedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 5, 1),
    _DiskNumUsedBytes_Type()
)
diskNumUsedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diskNumUsedBytes.setStatus("current")
if mibBuilder.loadTexts:
    diskNumUsedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    diskNumUsedBytes.setDescription("The number of used bytes.")


class _DiskNumFreeBytes_Type(Unsigned32):
    """Custom type diskNumFreeBytes based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DiskNumFreeBytes_Type.__name__ = "Unsigned32"
_DiskNumFreeBytes_Object = MibScalar
diskNumFreeBytes = _DiskNumFreeBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 5, 2),
    _DiskNumFreeBytes_Type()
)
diskNumFreeBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    diskNumFreeBytes.setStatus("current")
if mibBuilder.loadTexts:
    diskNumFreeBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    diskNumFreeBytes.setDescription("The number of free bytes.")
_RdrFormatterGrp_ObjectIdentity = ObjectIdentity
rdrFormatterGrp = _RdrFormatterGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6)
)


class _RdrFormatterEnable_Type(Integer32):
    """Custom type rdrFormatterEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_RdrFormatterEnable_Type.__name__ = "Integer32"
_RdrFormatterEnable_Object = MibScalar
rdrFormatterEnable = _RdrFormatterEnable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 1),
    _RdrFormatterEnable_Type()
)
rdrFormatterEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterEnable.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterEnable.setDescription("Indicates whether the RDR-formatter is enabled or disabled. When the RDR-formatter is enabled, it sends the reports it gets from the traffic processors to the Data Collector as defined in the rdrFormatterDestTable.")
_RdrFormatterDestTable_Object = MibTable
rdrFormatterDestTable = _RdrFormatterDestTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2)
)
if mibBuilder.loadTexts:
    rdrFormatterDestTable.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestTable.setDescription("The RDR-formatter destinations table (0 to 3 entries). This table lists the addresses of Data Collectors. If the RDR-formatter is enabled, the destination with the highest priority that a TCP connection to it can be established would receive the reports generated by the traffic processors.")
_RdrFormatterDestEntry_Object = MibTableRow
rdrFormatterDestEntry = _RdrFormatterDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1)
)
rdrFormatterDestEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "rdrFormatterDestIPAddr"),
    (0, "PCUBE-SE-MIB", "rdrFormatterDestPort"),
)
if mibBuilder.loadTexts:
    rdrFormatterDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestEntry.setDescription("A destination table entry.")
_RdrFormatterDestIPAddr_Type = IpAddress
_RdrFormatterDestIPAddr_Object = MibTableColumn
rdrFormatterDestIPAddr = _RdrFormatterDestIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 1),
    _RdrFormatterDestIPAddr_Type()
)
rdrFormatterDestIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestIPAddr.setDescription("The IP address of a Data Collector.")


class _RdrFormatterDestPort_Type(Integer32):
    """Custom type rdrFormatterDestPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_RdrFormatterDestPort_Type.__name__ = "Integer32"
_RdrFormatterDestPort_Object = MibTableColumn
rdrFormatterDestPort = _RdrFormatterDestPort_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 2),
    _RdrFormatterDestPort_Type()
)
rdrFormatterDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestPort.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestPort.setDescription("The TCP port on which the Data Collector listens.")


class _RdrFormatterDestPriority_Type(Integer32):
    """Custom type rdrFormatterDestPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_RdrFormatterDestPriority_Type.__name__ = "Integer32"
_RdrFormatterDestPriority_Object = MibTableColumn
rdrFormatterDestPriority = _RdrFormatterDestPriority_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 3),
    _RdrFormatterDestPriority_Type()
)
rdrFormatterDestPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestPriority.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestPriority.setDescription("The priority given to the Data Collector. The active Data Collector is the Data Collector with the highest priority and a TCP connection that is up.")


class _RdrFormatterDestStatus_Type(Integer32):
    """Custom type rdrFormatterDestStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2),
          ("standby", 3))
    )


_RdrFormatterDestStatus_Type.__name__ = "Integer32"
_RdrFormatterDestStatus_Object = MibTableColumn
rdrFormatterDestStatus = _RdrFormatterDestStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 4),
    _RdrFormatterDestStatus_Type()
)
rdrFormatterDestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestStatus.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestStatus.setDescription("In 'redundancy(2)' and in 'simpleLoadBalancing(3)' rdrFormatterForwardingMode there can be only one 'active' destination, which is where the reports are currently being sent to. In 'multicast(4)' modes all destinations will receive the active(2) status.")


class _RdrFormatterDestConnectionStatus_Type(Integer32):
    """Custom type rdrFormatterDestConnectionStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("down", 3))
    )


_RdrFormatterDestConnectionStatus_Type.__name__ = "Integer32"
_RdrFormatterDestConnectionStatus_Object = MibTableColumn
rdrFormatterDestConnectionStatus = _RdrFormatterDestConnectionStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 5),
    _RdrFormatterDestConnectionStatus_Type()
)
rdrFormatterDestConnectionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestConnectionStatus.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestConnectionStatus.setDescription("Indicates the status of TCP connection to this destination.")


class _RdrFormatterDestNumReportsSent_Type(Unsigned32):
    """Custom type rdrFormatterDestNumReportsSent based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterDestNumReportsSent_Type.__name__ = "Unsigned32"
_RdrFormatterDestNumReportsSent_Object = MibTableColumn
rdrFormatterDestNumReportsSent = _RdrFormatterDestNumReportsSent_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 6),
    _RdrFormatterDestNumReportsSent_Type()
)
rdrFormatterDestNumReportsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestNumReportsSent.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestNumReportsSent.setDescription("Indicates the number of reports sent by the RDR-formatter to this destination.")


class _RdrFormatterDestNumReportsDiscarded_Type(Unsigned32):
    """Custom type rdrFormatterDestNumReportsDiscarded based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterDestNumReportsDiscarded_Type.__name__ = "Unsigned32"
_RdrFormatterDestNumReportsDiscarded_Object = MibTableColumn
rdrFormatterDestNumReportsDiscarded = _RdrFormatterDestNumReportsDiscarded_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 7),
    _RdrFormatterDestNumReportsDiscarded_Type()
)
rdrFormatterDestNumReportsDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestNumReportsDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestNumReportsDiscarded.setDescription(" Indicates the number of reports dropped by the RDR-formatter on this destination.")


class _RdrFormatterDestReportRate_Type(Unsigned32):
    """Custom type rdrFormatterDestReportRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterDestReportRate_Type.__name__ = "Unsigned32"
_RdrFormatterDestReportRate_Object = MibTableColumn
rdrFormatterDestReportRate = _RdrFormatterDestReportRate_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 8),
    _RdrFormatterDestReportRate_Type()
)
rdrFormatterDestReportRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRate.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRate.setDescription("Indicates the rate of the reports (in reports per second) currently sent to this destination.")


class _RdrFormatterDestReportRatePeak_Type(Unsigned32):
    """Custom type rdrFormatterDestReportRatePeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterDestReportRatePeak_Type.__name__ = "Unsigned32"
_RdrFormatterDestReportRatePeak_Object = MibTableColumn
rdrFormatterDestReportRatePeak = _RdrFormatterDestReportRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 9),
    _RdrFormatterDestReportRatePeak_Type()
)
rdrFormatterDestReportRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRatePeak.setDescription("Indicates the maximum report rate sent to this destination.")
_RdrFormatterDestReportRatePeakTime_Type = TimeTicks
_RdrFormatterDestReportRatePeakTime_Object = MibTableColumn
rdrFormatterDestReportRatePeakTime = _RdrFormatterDestReportRatePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 2, 1, 10),
    _RdrFormatterDestReportRatePeakTime_Type()
)
rdrFormatterDestReportRatePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRatePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRatePeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rdrFormatterDestReportRatePeakTime.setDescription("Indicates the time since the rdrFormatterDestReportRatePeak value occurred.")


class _RdrFormatterNumReportsSent_Type(Unsigned32):
    """Custom type rdrFormatterNumReportsSent based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterNumReportsSent_Type.__name__ = "Unsigned32"
_RdrFormatterNumReportsSent_Object = MibScalar
rdrFormatterNumReportsSent = _RdrFormatterNumReportsSent_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 3),
    _RdrFormatterNumReportsSent_Type()
)
rdrFormatterNumReportsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterNumReportsSent.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterNumReportsSent.setDescription("Indicates the number of reports sent by the RDR-formatter.")


class _RdrFormatterNumReportsDiscarded_Type(Unsigned32):
    """Custom type rdrFormatterNumReportsDiscarded based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterNumReportsDiscarded_Type.__name__ = "Unsigned32"
_RdrFormatterNumReportsDiscarded_Object = MibScalar
rdrFormatterNumReportsDiscarded = _RdrFormatterNumReportsDiscarded_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 4),
    _RdrFormatterNumReportsDiscarded_Type()
)
rdrFormatterNumReportsDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterNumReportsDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterNumReportsDiscarded.setDescription("Indicates the number of reports dropped by the RDR-formatter.")
_RdrFormatterClearCountersTime_Type = TimeTicks
_RdrFormatterClearCountersTime_Object = MibScalar
rdrFormatterClearCountersTime = _RdrFormatterClearCountersTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 5),
    _RdrFormatterClearCountersTime_Type()
)
rdrFormatterClearCountersTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rdrFormatterClearCountersTime.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterClearCountersTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rdrFormatterClearCountersTime.setDescription("The time since RDR-formatter counters were last cleared. Writing a 0 to this object causes the RDR-formatter counters to be cleared.")


class _RdrFormatterReportRate_Type(Unsigned32):
    """Custom type rdrFormatterReportRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterReportRate_Type.__name__ = "Unsigned32"
_RdrFormatterReportRate_Object = MibScalar
rdrFormatterReportRate = _RdrFormatterReportRate_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 6),
    _RdrFormatterReportRate_Type()
)
rdrFormatterReportRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterReportRate.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterReportRate.setDescription("Indicates the rate of the reports (in reports per second) currently sent to all of the destinations.")


class _RdrFormatterReportRatePeak_Type(Unsigned32):
    """Custom type rdrFormatterReportRatePeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterReportRatePeak_Type.__name__ = "Unsigned32"
_RdrFormatterReportRatePeak_Object = MibScalar
rdrFormatterReportRatePeak = _RdrFormatterReportRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 7),
    _RdrFormatterReportRatePeak_Type()
)
rdrFormatterReportRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterReportRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterReportRatePeak.setDescription("Indicates the maximum report rate sent to all of the destinations.")
_RdrFormatterReportRatePeakTime_Type = TimeTicks
_RdrFormatterReportRatePeakTime_Object = MibScalar
rdrFormatterReportRatePeakTime = _RdrFormatterReportRatePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 8),
    _RdrFormatterReportRatePeakTime_Type()
)
rdrFormatterReportRatePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterReportRatePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterReportRatePeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rdrFormatterReportRatePeakTime.setDescription("Indicates the time since the rdrFormatterReportRatePeak value occurred.")


class _RdrFormatterProtocol_Type(Integer32):
    """Custom type rdrFormatterProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("rdrv1", 2),
          ("rdrv2", 3))
    )


_RdrFormatterProtocol_Type.__name__ = "Integer32"
_RdrFormatterProtocol_Object = MibScalar
rdrFormatterProtocol = _RdrFormatterProtocol_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 9),
    _RdrFormatterProtocol_Type()
)
rdrFormatterProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterProtocol.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterProtocol.setDescription("Indicates the RDR protocol currently in use.")


class _RdrFormatterForwardingMode_Type(Integer32):
    """Custom type rdrFormatterForwardingMode based on Integer32"""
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
        *(("other", 1),
          ("redundancy", 2),
          ("simpleLoadBalancing", 3),
          ("multicast", 4))
    )


_RdrFormatterForwardingMode_Type.__name__ = "Integer32"
_RdrFormatterForwardingMode_Object = MibScalar
rdrFormatterForwardingMode = _RdrFormatterForwardingMode_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 10),
    _RdrFormatterForwardingMode_Type()
)
rdrFormatterForwardingMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterForwardingMode.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterForwardingMode.setDescription("Indicates the mode of how the RDR formatter sends the reports to its destinations.")
_RdrFormatterCategoryTable_Object = MibTable
rdrFormatterCategoryTable = _RdrFormatterCategoryTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11)
)
if mibBuilder.loadTexts:
    rdrFormatterCategoryTable.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryTable.setDescription("The RDR-formatter Category table. Describes the different categories of RDRs and RDR destination groups.")
_RdrFormatterCategoryEntry_Object = MibTableRow
rdrFormatterCategoryEntry = _RdrFormatterCategoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1)
)
rdrFormatterCategoryEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "rdrFormatterCategoryIndex"),
)
if mibBuilder.loadTexts:
    rdrFormatterCategoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryEntry.setDescription("A category table entry.")


class _RdrFormatterCategoryIndex_Type(Integer32):
    """Custom type rdrFormatterCategoryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4),
    )


_RdrFormatterCategoryIndex_Type.__name__ = "Integer32"
_RdrFormatterCategoryIndex_Object = MibTableColumn
rdrFormatterCategoryIndex = _RdrFormatterCategoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 1),
    _RdrFormatterCategoryIndex_Type()
)
rdrFormatterCategoryIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryIndex.setDescription("The category number.")
_RdrFormatterCategoryName_Type = SnmpAdminString
_RdrFormatterCategoryName_Object = MibTableColumn
rdrFormatterCategoryName = _RdrFormatterCategoryName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 2),
    _RdrFormatterCategoryName_Type()
)
rdrFormatterCategoryName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryName.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryName.setDescription("The name given to this category.")


class _RdrFormatterCategoryNumReportsSent_Type(Unsigned32):
    """Custom type rdrFormatterCategoryNumReportsSent based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterCategoryNumReportsSent_Type.__name__ = "Unsigned32"
_RdrFormatterCategoryNumReportsSent_Object = MibTableColumn
rdrFormatterCategoryNumReportsSent = _RdrFormatterCategoryNumReportsSent_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 3),
    _RdrFormatterCategoryNumReportsSent_Type()
)
rdrFormatterCategoryNumReportsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryNumReportsSent.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryNumReportsSent.setDescription("Indicates the number of reports sent by the RDR-formatter to this category.")


class _RdrFormatterCategoryNumReportsDiscarded_Type(Unsigned32):
    """Custom type rdrFormatterCategoryNumReportsDiscarded based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterCategoryNumReportsDiscarded_Type.__name__ = "Unsigned32"
_RdrFormatterCategoryNumReportsDiscarded_Object = MibTableColumn
rdrFormatterCategoryNumReportsDiscarded = _RdrFormatterCategoryNumReportsDiscarded_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 4),
    _RdrFormatterCategoryNumReportsDiscarded_Type()
)
rdrFormatterCategoryNumReportsDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryNumReportsDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryNumReportsDiscarded.setDescription("Indicates the number of reports dropped by the RDR-formatter on this category.")


class _RdrFormatterCategoryReportRate_Type(Unsigned32):
    """Custom type rdrFormatterCategoryReportRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterCategoryReportRate_Type.__name__ = "Unsigned32"
_RdrFormatterCategoryReportRate_Object = MibTableColumn
rdrFormatterCategoryReportRate = _RdrFormatterCategoryReportRate_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 5),
    _RdrFormatterCategoryReportRate_Type()
)
rdrFormatterCategoryReportRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRate.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRate.setDescription("Indicates the rate of the reports (in reports per second) currently sent to this category.")


class _RdrFormatterCategoryReportRatePeak_Type(Unsigned32):
    """Custom type rdrFormatterCategoryReportRatePeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterCategoryReportRatePeak_Type.__name__ = "Unsigned32"
_RdrFormatterCategoryReportRatePeak_Object = MibTableColumn
rdrFormatterCategoryReportRatePeak = _RdrFormatterCategoryReportRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 6),
    _RdrFormatterCategoryReportRatePeak_Type()
)
rdrFormatterCategoryReportRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRatePeak.setDescription("Indicates the maximum report rate sent to this category.")
_RdrFormatterCategoryReportRatePeakTime_Type = TimeTicks
_RdrFormatterCategoryReportRatePeakTime_Object = MibTableColumn
rdrFormatterCategoryReportRatePeakTime = _RdrFormatterCategoryReportRatePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 7),
    _RdrFormatterCategoryReportRatePeakTime_Type()
)
rdrFormatterCategoryReportRatePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRatePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRatePeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rdrFormatterCategoryReportRatePeakTime.setDescription("Indicates the time since the rdrFormatterCategoryReportRatePeak value occurred.")


class _RdrFormatterCategoryNumReportsQueued_Type(Unsigned32):
    """Custom type rdrFormatterCategoryNumReportsQueued based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_RdrFormatterCategoryNumReportsQueued_Type.__name__ = "Unsigned32"
_RdrFormatterCategoryNumReportsQueued_Object = MibTableColumn
rdrFormatterCategoryNumReportsQueued = _RdrFormatterCategoryNumReportsQueued_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 11, 1, 8),
    _RdrFormatterCategoryNumReportsQueued_Type()
)
rdrFormatterCategoryNumReportsQueued.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryNumReportsQueued.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryNumReportsQueued.setDescription("Indicates the amount of pending reports in this category.")
_RdrFormatterCategoryDestTable_Object = MibTable
rdrFormatterCategoryDestTable = _RdrFormatterCategoryDestTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 12)
)
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestTable.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestTable.setDescription("The RDR-formatter Category destinations table. This table lists the addresses of Data Collectors. If the RDR-formatter is enabled, the destination with the highest priority that a TCP connection to it can be established would receive the reports generated by the traffic processors.")
_RdrFormatterCategoryDestEntry_Object = MibTableRow
rdrFormatterCategoryDestEntry = _RdrFormatterCategoryDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 12, 1)
)
rdrFormatterCategoryDestEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "rdrFormatterCategoryIndex"),
    (0, "PCUBE-SE-MIB", "rdrFormatterDestIPAddr"),
    (0, "PCUBE-SE-MIB", "rdrFormatterDestPort"),
)
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestEntry.setDescription("A destination table entry.")


class _RdrFormatterCategoryDestPriority_Type(Integer32):
    """Custom type rdrFormatterCategoryDestPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_RdrFormatterCategoryDestPriority_Type.__name__ = "Integer32"
_RdrFormatterCategoryDestPriority_Object = MibTableColumn
rdrFormatterCategoryDestPriority = _RdrFormatterCategoryDestPriority_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 12, 1, 1),
    _RdrFormatterCategoryDestPriority_Type()
)
rdrFormatterCategoryDestPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestPriority.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestPriority.setDescription("The priority given to the Data Collector for this category. The active Data Collector is the Data Collector with the highest priority and a TCP connection that is up.")


class _RdrFormatterCategoryDestStatus_Type(Integer32):
    """Custom type rdrFormatterCategoryDestStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2),
          ("standby", 3))
    )


_RdrFormatterCategoryDestStatus_Type.__name__ = "Integer32"
_RdrFormatterCategoryDestStatus_Object = MibTableColumn
rdrFormatterCategoryDestStatus = _RdrFormatterCategoryDestStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 6, 12, 1, 2),
    _RdrFormatterCategoryDestStatus_Type()
)
rdrFormatterCategoryDestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestStatus.setStatus("current")
if mibBuilder.loadTexts:
    rdrFormatterCategoryDestStatus.setDescription("In modes 'redundancy(2)' and in 'simpleLoadBalancing(3)' there can be only one 'active' destination, which is the destination to which reports are being sent. In 'multicast(4)' modes all destination will receive the 'active(2)' status.")
_LoggerGrp_ObjectIdentity = ObjectIdentity
loggerGrp = _LoggerGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7)
)


class _LoggerUserLogEnable_Type(Integer32):
    """Custom type loggerUserLogEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_LoggerUserLogEnable_Type.__name__ = "Integer32"
_LoggerUserLogEnable_Object = MibScalar
loggerUserLogEnable = _LoggerUserLogEnable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7, 1),
    _LoggerUserLogEnable_Type()
)
loggerUserLogEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    loggerUserLogEnable.setStatus("current")
if mibBuilder.loadTexts:
    loggerUserLogEnable.setDescription("Indicates whether the logging of user information is enabled or disabled.")


class _LoggerUserLogNumInfo_Type(Unsigned32):
    """Custom type loggerUserLogNumInfo based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_LoggerUserLogNumInfo_Type.__name__ = "Unsigned32"
_LoggerUserLogNumInfo_Object = MibScalar
loggerUserLogNumInfo = _LoggerUserLogNumInfo_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7, 2),
    _LoggerUserLogNumInfo_Type()
)
loggerUserLogNumInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    loggerUserLogNumInfo.setStatus("current")
if mibBuilder.loadTexts:
    loggerUserLogNumInfo.setDescription("Indicates the number of Info messages logged into the user log file since last reboot or last time the counter was cleared.")


class _LoggerUserLogNumWarning_Type(Unsigned32):
    """Custom type loggerUserLogNumWarning based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_LoggerUserLogNumWarning_Type.__name__ = "Unsigned32"
_LoggerUserLogNumWarning_Object = MibScalar
loggerUserLogNumWarning = _LoggerUserLogNumWarning_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7, 3),
    _LoggerUserLogNumWarning_Type()
)
loggerUserLogNumWarning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    loggerUserLogNumWarning.setStatus("current")
if mibBuilder.loadTexts:
    loggerUserLogNumWarning.setDescription("Indicates the number of Warning messages logged into the user log file since last reboot or last time the counter was cleared.")


class _LoggerUserLogNumError_Type(Unsigned32):
    """Custom type loggerUserLogNumError based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_LoggerUserLogNumError_Type.__name__ = "Unsigned32"
_LoggerUserLogNumError_Object = MibScalar
loggerUserLogNumError = _LoggerUserLogNumError_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7, 4),
    _LoggerUserLogNumError_Type()
)
loggerUserLogNumError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    loggerUserLogNumError.setStatus("current")
if mibBuilder.loadTexts:
    loggerUserLogNumError.setDescription("Indicates the number of Error messages logged into the user log file since last reboot or last time the counter was cleared.")


class _LoggerUserLogNumFatal_Type(Unsigned32):
    """Custom type loggerUserLogNumFatal based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_LoggerUserLogNumFatal_Type.__name__ = "Unsigned32"
_LoggerUserLogNumFatal_Object = MibScalar
loggerUserLogNumFatal = _LoggerUserLogNumFatal_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7, 5),
    _LoggerUserLogNumFatal_Type()
)
loggerUserLogNumFatal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    loggerUserLogNumFatal.setStatus("current")
if mibBuilder.loadTexts:
    loggerUserLogNumFatal.setDescription("Indicates the number of Fatal messages logged into the User-Log since last reboot or last time the counter was cleared.")
_LoggerUserLogClearCountersTime_Type = TimeTicks
_LoggerUserLogClearCountersTime_Object = MibScalar
loggerUserLogClearCountersTime = _LoggerUserLogClearCountersTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 7, 6),
    _LoggerUserLogClearCountersTime_Type()
)
loggerUserLogClearCountersTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    loggerUserLogClearCountersTime.setStatus("current")
if mibBuilder.loadTexts:
    loggerUserLogClearCountersTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    loggerUserLogClearCountersTime.setDescription("The time since user log counters were last cleared. Writing a 0 to this object causes the user log counters to be cleared.")
_SubscribersGrp_ObjectIdentity = ObjectIdentity
subscribersGrp = _SubscribersGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8)
)
_SubscribersInfoTable_Object = MibTable
subscribersInfoTable = _SubscribersInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1)
)
if mibBuilder.loadTexts:
    subscribersInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    subscribersInfoTable.setDescription("The subscribers information table consists of data regarding subscribers management operations performed.")
_SubscribersInfoEntry_Object = MibTableRow
subscribersInfoEntry = _SubscribersInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1)
)
subscribersInfoEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
)
if mibBuilder.loadTexts:
    subscribersInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscribersInfoEntry.setDescription("A SubscribersInfoEntry entry.")


class _SubscribersNumIntroduced_Type(Unsigned32):
    """Custom type subscribersNumIntroduced based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumIntroduced_Type.__name__ = "Unsigned32"
_SubscribersNumIntroduced_Object = MibTableColumn
subscribersNumIntroduced = _SubscribersNumIntroduced_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 1),
    _SubscribersNumIntroduced_Type()
)
subscribersNumIntroduced.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumIntroduced.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumIntroduced.setDescription("Indicates the current number of subscribers introduced to the SCE. These subscribers may or may not have IP address or VLAN mappings. Subscribers who do not have mappings of any kind cannot be associated with traffic, thus will be served by the SCE according to the default settings. ")


class _SubscribersNumFree_Type(Unsigned32):
    """Custom type subscribersNumFree based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumFree_Type.__name__ = "Unsigned32"
_SubscribersNumFree_Object = MibTableColumn
subscribersNumFree = _SubscribersNumFree_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 2),
    _SubscribersNumFree_Type()
)
subscribersNumFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumFree.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumFree.setDescription("Indicates the number of subscribers that may be introduced in addition to the subscribers that are already introduced to the SCE (subscribersNumIntroduced).")


class _SubscribersNumIpAddrMappings_Type(Unsigned32):
    """Custom type subscribersNumIpAddrMappings based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumIpAddrMappings_Type.__name__ = "Unsigned32"
_SubscribersNumIpAddrMappings_Object = MibTableColumn
subscribersNumIpAddrMappings = _SubscribersNumIpAddrMappings_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 3),
    _SubscribersNumIpAddrMappings_Type()
)
subscribersNumIpAddrMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumIpAddrMappings.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumIpAddrMappings.setDescription("Indicates the current number of 'IP address to subscriber' mappings.")


class _SubscribersNumIpAddrMappingsFree_Type(Unsigned32):
    """Custom type subscribersNumIpAddrMappingsFree based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumIpAddrMappingsFree_Type.__name__ = "Unsigned32"
_SubscribersNumIpAddrMappingsFree_Object = MibTableColumn
subscribersNumIpAddrMappingsFree = _SubscribersNumIpAddrMappingsFree_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 4),
    _SubscribersNumIpAddrMappingsFree_Type()
)
subscribersNumIpAddrMappingsFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumIpAddrMappingsFree.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumIpAddrMappingsFree.setDescription("Indicates the number of free 'IP address to subscriber' mappings that may be used for defining new mappings.")


class _SubscribersNumIpRangeMappings_Type(Unsigned32):
    """Custom type subscribersNumIpRangeMappings based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumIpRangeMappings_Type.__name__ = "Unsigned32"
_SubscribersNumIpRangeMappings_Object = MibTableColumn
subscribersNumIpRangeMappings = _SubscribersNumIpRangeMappings_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 5),
    _SubscribersNumIpRangeMappings_Type()
)
subscribersNumIpRangeMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumIpRangeMappings.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumIpRangeMappings.setDescription("Indicates the current number of 'IP-range to subscriber' mappings.")


class _SubscribersNumIpRangeMappingsFree_Type(Unsigned32):
    """Custom type subscribersNumIpRangeMappingsFree based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumIpRangeMappingsFree_Type.__name__ = "Unsigned32"
_SubscribersNumIpRangeMappingsFree_Object = MibTableColumn
subscribersNumIpRangeMappingsFree = _SubscribersNumIpRangeMappingsFree_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 6),
    _SubscribersNumIpRangeMappingsFree_Type()
)
subscribersNumIpRangeMappingsFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumIpRangeMappingsFree.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumIpRangeMappingsFree.setDescription("Indicates the number of free 'IP-range to subscriber' mappings that may be used for defining new mappings.")


class _SubscribersNumVlanMappings_Type(Unsigned32):
    """Custom type subscribersNumVlanMappings based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumVlanMappings_Type.__name__ = "Unsigned32"
_SubscribersNumVlanMappings_Object = MibTableColumn
subscribersNumVlanMappings = _SubscribersNumVlanMappings_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 7),
    _SubscribersNumVlanMappings_Type()
)
subscribersNumVlanMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumVlanMappings.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumVlanMappings.setDescription("Indicates the current number of VLAN to subscribers mappings.")


class _SubscribersNumVlanMappingsFree_Type(Unsigned32):
    """Custom type subscribersNumVlanMappingsFree based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumVlanMappingsFree_Type.__name__ = "Unsigned32"
_SubscribersNumVlanMappingsFree_Object = MibTableColumn
subscribersNumVlanMappingsFree = _SubscribersNumVlanMappingsFree_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 8),
    _SubscribersNumVlanMappingsFree_Type()
)
subscribersNumVlanMappingsFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumVlanMappingsFree.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumVlanMappingsFree.setDescription("Indicates the number of free 'VLAN to subscriber' mappings that may be used for defining new mappings.")


class _SubscribersNumActive_Type(Unsigned32):
    """Custom type subscribersNumActive based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumActive_Type.__name__ = "Unsigned32"
_SubscribersNumActive_Object = MibTableColumn
subscribersNumActive = _SubscribersNumActive_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 9),
    _SubscribersNumActive_Type()
)
subscribersNumActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumActive.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumActive.setDescription("Indicates the current number of active subscribers, these subscribers necessarily have an IP address or VLAN mappings that define the traffic that should be associated and served according to the subscriber service agreement.")


class _SubscribersNumActivePeak_Type(Unsigned32):
    """Custom type subscribersNumActivePeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumActivePeak_Type.__name__ = "Unsigned32"
_SubscribersNumActivePeak_Object = MibTableColumn
subscribersNumActivePeak = _SubscribersNumActivePeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 10),
    _SubscribersNumActivePeak_Type()
)
subscribersNumActivePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumActivePeak.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumActivePeak.setDescription("Indicates the peak value of subscribersNumActive since the last time it was cleared or the system started.")
_SubscribersNumActivePeakTime_Type = TimeTicks
_SubscribersNumActivePeakTime_Object = MibTableColumn
subscribersNumActivePeakTime = _SubscribersNumActivePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 11),
    _SubscribersNumActivePeakTime_Type()
)
subscribersNumActivePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumActivePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumActivePeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    subscribersNumActivePeakTime.setDescription("Indicates the time since the subscribersNumActivePeak value occurred.")


class _SubscribersNumUpdates_Type(Unsigned32):
    """Custom type subscribersNumUpdates based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumUpdates_Type.__name__ = "Unsigned32"
_SubscribersNumUpdates_Object = MibTableColumn
subscribersNumUpdates = _SubscribersNumUpdates_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 12),
    _SubscribersNumUpdates_Type()
)
subscribersNumUpdates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumUpdates.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumUpdates.setDescription("Indicates the accumulated number of subscribers database updates received by the SCE.")
_SubscribersCountersClearTime_Type = TimeTicks
_SubscribersCountersClearTime_Object = MibTableColumn
subscribersCountersClearTime = _SubscribersCountersClearTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 13),
    _SubscribersCountersClearTime_Type()
)
subscribersCountersClearTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    subscribersCountersClearTime.setStatus("current")
if mibBuilder.loadTexts:
    subscribersCountersClearTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    subscribersCountersClearTime.setDescription("Indicates the time since the subscribers counters were cleared. Writing a 0 to this object causes the counters to be cleared.")


class _SubscribersNumTpIpRanges_Type(Unsigned32):
    """Custom type subscribersNumTpIpRanges based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumTpIpRanges_Type.__name__ = "Unsigned32"
_SubscribersNumTpIpRanges_Object = MibTableColumn
subscribersNumTpIpRanges = _SubscribersNumTpIpRanges_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 14),
    _SubscribersNumTpIpRanges_Type()
)
subscribersNumTpIpRanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumTpIpRanges.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumTpIpRanges.setDescription("Indicates the current number of 'Traffic Processor IP ranges' used.")


class _SubscribersNumTpIpRangesFree_Type(Unsigned32):
    """Custom type subscribersNumTpIpRangesFree based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumTpIpRangesFree_Type.__name__ = "Unsigned32"
_SubscribersNumTpIpRangesFree_Object = MibTableColumn
subscribersNumTpIpRangesFree = _SubscribersNumTpIpRangesFree_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 15),
    _SubscribersNumTpIpRangesFree_Type()
)
subscribersNumTpIpRangesFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumTpIpRangesFree.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumTpIpRangesFree.setDescription("Indicates the number of free 'Traffic Processor IP ranges'.")


class _SubscribersNumAnonymous_Type(Unsigned32):
    """Custom type subscribersNumAnonymous based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumAnonymous_Type.__name__ = "Unsigned32"
_SubscribersNumAnonymous_Object = MibTableColumn
subscribersNumAnonymous = _SubscribersNumAnonymous_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 16),
    _SubscribersNumAnonymous_Type()
)
subscribersNumAnonymous.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumAnonymous.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumAnonymous.setDescription("Indicates the current number of anonymous subscribers.")


class _SubscribersNumWithSessions_Type(Unsigned32):
    """Custom type subscribersNumWithSessions based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SubscribersNumWithSessions_Type.__name__ = "Unsigned32"
_SubscribersNumWithSessions_Object = MibTableColumn
subscribersNumWithSessions = _SubscribersNumWithSessions_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 1, 1, 17),
    _SubscribersNumWithSessions_Type()
)
subscribersNumWithSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscribersNumWithSessions.setStatus("current")
if mibBuilder.loadTexts:
    subscribersNumWithSessions.setDescription("Indicates the current number of subscribers with open sessions.")
_SubscribersPropertiesTable_Object = MibTable
subscribersPropertiesTable = _SubscribersPropertiesTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 2)
)
if mibBuilder.loadTexts:
    subscribersPropertiesTable.setStatus("current")
if mibBuilder.loadTexts:
    subscribersPropertiesTable.setDescription("The subscribers properties table provides the list of properties available for each subscriber.")
_SubscribersPropertiesEntry_Object = MibTableRow
subscribersPropertiesEntry = _SubscribersPropertiesEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 2, 1)
)
subscribersPropertiesEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "spIndex"),
)
if mibBuilder.loadTexts:
    subscribersPropertiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscribersPropertiesEntry.setDescription("A subscribersPropertiesTable entry.")


class _SpIndex_Type(Integer32):
    """Custom type spIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_SpIndex_Type.__name__ = "Integer32"
_SpIndex_Object = MibTableColumn
spIndex = _SpIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 2, 1, 1),
    _SpIndex_Type()
)
spIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    spIndex.setStatus("current")
if mibBuilder.loadTexts:
    spIndex.setDescription("An index value that uniquely identify the property.")


class _SpName_Type(SnmpAdminString):
    """Custom type spName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_SpName_Type.__name__ = "SnmpAdminString"
_SpName_Object = MibTableColumn
spName = _SpName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 2, 1, 2),
    _SpName_Type()
)
spName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    spName.setStatus("current")
if mibBuilder.loadTexts:
    spName.setDescription("Subscriber property name.")
_SpType_Type = SnmpAdminString
_SpType_Object = MibTableColumn
spType = _SpType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 2, 1, 3),
    _SpType_Type()
)
spType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    spType.setStatus("current")
if mibBuilder.loadTexts:
    spType.setDescription("Subscriber application property type in respect to: variable type (integer, boolean, string etc), number of elements (scalar or array) and restrictions if any exist.")
_SubscribersPropertiesValueTable_Object = MibTable
subscribersPropertiesValueTable = _SubscribersPropertiesValueTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3)
)
if mibBuilder.loadTexts:
    subscribersPropertiesValueTable.setStatus("current")
if mibBuilder.loadTexts:
    subscribersPropertiesValueTable.setDescription("The subscribers properties value table is used to provide subscriber properties values for subscribers introduced into the SCE. An entry must be created by setting the entry's spvRowStatus object with createAndGo (4) before setting any other of the entry's objects. To specify the subscriber's property set the spvSubName and spvPropertyName objects. The spvPropertyName must be one of the properties from the subscribersPropertiesTable. To remove an entry set the spvRowStatus object with destroy (6). To poll the subscriber property the manager need to poll the spvPropertyStringValue, the spvPropertyUintValue or the spvPropertyCounter64Value objects. The table is cleared when the application is unloaded.")
_SubscribersPropertiesValueEntry_Object = MibTableRow
subscribersPropertiesValueEntry = _SubscribersPropertiesValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1)
)
subscribersPropertiesValueEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "spvIndex"),
)
if mibBuilder.loadTexts:
    subscribersPropertiesValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscribersPropertiesValueEntry.setDescription("A subscribersPropertiesValueTable entry.")


class _SpvIndex_Type(Integer32):
    """Custom type spvIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_SpvIndex_Type.__name__ = "Integer32"
_SpvIndex_Object = MibTableColumn
spvIndex = _SpvIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 1),
    _SpvIndex_Type()
)
spvIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    spvIndex.setStatus("current")
if mibBuilder.loadTexts:
    spvIndex.setDescription("A index to the table.")


class _SpvSubName_Type(SnmpAdminString):
    """Custom type spvSubName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 40),
    )


_SpvSubName_Type.__name__ = "SnmpAdminString"
_SpvSubName_Object = MibTableColumn
spvSubName = _SpvSubName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 2),
    _SpvSubName_Type()
)
spvSubName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    spvSubName.setStatus("current")
if mibBuilder.loadTexts:
    spvSubName.setDescription("A name that uniquely identifies the subscriber.")


class _SpvPropertyName_Type(SnmpAdminString):
    """Custom type spvPropertyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_SpvPropertyName_Type.__name__ = "SnmpAdminString"
_SpvPropertyName_Object = MibTableColumn
spvPropertyName = _SpvPropertyName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 3),
    _SpvPropertyName_Type()
)
spvPropertyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    spvPropertyName.setStatus("current")
if mibBuilder.loadTexts:
    spvPropertyName.setDescription("A name that uniquely identifies the subscriber property. Array type properties may be accessed each element at a time in C like format, e.g. x[1], or y[1][2].")
_SpvRowStatus_Type = RowStatus
_SpvRowStatus_Object = MibTableColumn
spvRowStatus = _SpvRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 4),
    _SpvRowStatus_Type()
)
spvRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    spvRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    spvRowStatus.setDescription("This object controls creation of a table entry. Only setting the createAndGo (4) and destroy (6) will change the status of the entry.")


class _SpvPropertyStringValue_Type(SnmpAdminString):
    """Custom type spvPropertyStringValue based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_SpvPropertyStringValue_Type.__name__ = "SnmpAdminString"
_SpvPropertyStringValue_Object = MibTableColumn
spvPropertyStringValue = _SpvPropertyStringValue_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 5),
    _SpvPropertyStringValue_Type()
)
spvPropertyStringValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    spvPropertyStringValue.setStatus("current")
if mibBuilder.loadTexts:
    spvPropertyStringValue.setDescription("The value of the subscriber property in string format.")


class _SpvPropertyUintValue_Type(Unsigned32):
    """Custom type spvPropertyUintValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_SpvPropertyUintValue_Type.__name__ = "Unsigned32"
_SpvPropertyUintValue_Object = MibTableColumn
spvPropertyUintValue = _SpvPropertyUintValue_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 6),
    _SpvPropertyUintValue_Type()
)
spvPropertyUintValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    spvPropertyUintValue.setStatus("current")
if mibBuilder.loadTexts:
    spvPropertyUintValue.setDescription("The value of the subscriber property in unsigned integer. If the property can't be casted to unsigned integer this object returns zero.")
_SpvPropertyCounter64Value_Type = Counter64
_SpvPropertyCounter64Value_Object = MibTableColumn
spvPropertyCounter64Value = _SpvPropertyCounter64Value_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 8, 3, 1, 7),
    _SpvPropertyCounter64Value_Type()
)
spvPropertyCounter64Value.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    spvPropertyCounter64Value.setStatus("current")
if mibBuilder.loadTexts:
    spvPropertyCounter64Value.setDescription("The value of the subscriber property in Counter64. If the property can't be casted to Counter64 this object returns zero.")
_TrafficProcessorGrp_ObjectIdentity = ObjectIdentity
trafficProcessorGrp = _TrafficProcessorGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9)
)
_TpInfoTable_Object = MibTable
tpInfoTable = _TpInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1)
)
if mibBuilder.loadTexts:
    tpInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    tpInfoTable.setDescription("The Traffic Processor Info table consists of data regarding traffic handled by the traffic processors by classification of packets and flows.")
_TpInfoEntry_Object = MibTableRow
tpInfoEntry = _TpInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1)
)
tpInfoEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "tpModuleIndex"),
    (0, "PCUBE-SE-MIB", "tpIndex"),
)
if mibBuilder.loadTexts:
    tpInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    tpInfoEntry.setDescription("A tpInfoTable entry.")


class _TpModuleIndex_Type(Integer32):
    """Custom type tpModuleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TpModuleIndex_Type.__name__ = "Integer32"
_TpModuleIndex_Object = MibTableColumn
tpModuleIndex = _TpModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 1),
    _TpModuleIndex_Type()
)
tpModuleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    tpModuleIndex.setDescription("An index value that uniquely identifies the module where this traffic processor is located.")


class _TpIndex_Type(Integer32):
    """Custom type tpIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TpIndex_Type.__name__ = "Integer32"
_TpIndex_Object = MibTableColumn
tpIndex = _TpIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 2),
    _TpIndex_Type()
)
tpIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpIndex.setStatus("current")
if mibBuilder.loadTexts:
    tpIndex.setDescription("An index value that uniquely identifies this traffic processor within a module. The value is determined by the location of the traffic processor on the module. Valid entries are 1 to the value of moduleNumTrafficProcessors for this module.")


class _TpTotalNumHandledPackets_Type(Unsigned32):
    """Custom type tpTotalNumHandledPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumHandledPackets_Type.__name__ = "Unsigned32"
_TpTotalNumHandledPackets_Object = MibTableColumn
tpTotalNumHandledPackets = _TpTotalNumHandledPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 3),
    _TpTotalNumHandledPackets_Type()
)
tpTotalNumHandledPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumHandledPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumHandledPackets.setDescription("Indicates the accumulated number of packets handled by this traffic processor since last reboot or last time this counter was cleared.")


class _TpTotalNumHandledFlows_Type(Unsigned32):
    """Custom type tpTotalNumHandledFlows based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumHandledFlows_Type.__name__ = "Unsigned32"
_TpTotalNumHandledFlows_Object = MibTableColumn
tpTotalNumHandledFlows = _TpTotalNumHandledFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 4),
    _TpTotalNumHandledFlows_Type()
)
tpTotalNumHandledFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumHandledFlows.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumHandledFlows.setDescription("Indicates the accumulated number of flows handled by this traffic Processor since last reboot or last time this counter was cleared.")


class _TpNumActiveFlows_Type(Unsigned32):
    """Custom type tpNumActiveFlows based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumActiveFlows_Type.__name__ = "Unsigned32"
_TpNumActiveFlows_Object = MibTableColumn
tpNumActiveFlows = _TpNumActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 5),
    _TpNumActiveFlows_Type()
)
tpNumActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    tpNumActiveFlows.setDescription("Indicates the number of flows currently being handled by this traffic processor.")


class _TpNumActiveFlowsPeak_Type(Unsigned32):
    """Custom type tpNumActiveFlowsPeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumActiveFlowsPeak_Type.__name__ = "Unsigned32"
_TpNumActiveFlowsPeak_Object = MibTableColumn
tpNumActiveFlowsPeak = _TpNumActiveFlowsPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 6),
    _TpNumActiveFlowsPeak_Type()
)
tpNumActiveFlowsPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumActiveFlowsPeak.setStatus("current")
if mibBuilder.loadTexts:
    tpNumActiveFlowsPeak.setDescription("Indicates the peak value of tpNumActiveFlows since the last time it was cleared or the system started.")
_TpNumActiveFlowsPeakTime_Type = TimeTicks
_TpNumActiveFlowsPeakTime_Object = MibTableColumn
tpNumActiveFlowsPeakTime = _TpNumActiveFlowsPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 7),
    _TpNumActiveFlowsPeakTime_Type()
)
tpNumActiveFlowsPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumActiveFlowsPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpNumActiveFlowsPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpNumActiveFlowsPeakTime.setDescription("Indicates the time since the tpNumActiveFlowsPeak value occurred.")


class _TpNumTcpActiveFlows_Type(Unsigned32):
    """Custom type tpNumTcpActiveFlows based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumTcpActiveFlows_Type.__name__ = "Unsigned32"
_TpNumTcpActiveFlows_Object = MibTableColumn
tpNumTcpActiveFlows = _TpNumTcpActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 8),
    _TpNumTcpActiveFlows_Type()
)
tpNumTcpActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlows.setDescription("Indicates the number of TCP flows currently being handled by this traffic processor.")


class _TpNumTcpActiveFlowsPeak_Type(Unsigned32):
    """Custom type tpNumTcpActiveFlowsPeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumTcpActiveFlowsPeak_Type.__name__ = "Unsigned32"
_TpNumTcpActiveFlowsPeak_Object = MibTableColumn
tpNumTcpActiveFlowsPeak = _TpNumTcpActiveFlowsPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 9),
    _TpNumTcpActiveFlowsPeak_Type()
)
tpNumTcpActiveFlowsPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlowsPeak.setStatus("current")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlowsPeak.setDescription("Indicates the peak value of tpNumTcpActiveFlows since the last time it was cleared or the system started.")
_TpNumTcpActiveFlowsPeakTime_Type = TimeTicks
_TpNumTcpActiveFlowsPeakTime_Object = MibTableColumn
tpNumTcpActiveFlowsPeakTime = _TpNumTcpActiveFlowsPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 10),
    _TpNumTcpActiveFlowsPeakTime_Type()
)
tpNumTcpActiveFlowsPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlowsPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlowsPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpNumTcpActiveFlowsPeakTime.setDescription("Indicates the time since the tpNumTcpActiveFlowsPeak value occurred.")


class _TpNumUdpActiveFlows_Type(Unsigned32):
    """Custom type tpNumUdpActiveFlows based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumUdpActiveFlows_Type.__name__ = "Unsigned32"
_TpNumUdpActiveFlows_Object = MibTableColumn
tpNumUdpActiveFlows = _TpNumUdpActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 11),
    _TpNumUdpActiveFlows_Type()
)
tpNumUdpActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlows.setDescription("Indicates the number of UDP flows currently being handled by this traffic processor.")


class _TpNumUdpActiveFlowsPeak_Type(Unsigned32):
    """Custom type tpNumUdpActiveFlowsPeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumUdpActiveFlowsPeak_Type.__name__ = "Unsigned32"
_TpNumUdpActiveFlowsPeak_Object = MibTableColumn
tpNumUdpActiveFlowsPeak = _TpNumUdpActiveFlowsPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 12),
    _TpNumUdpActiveFlowsPeak_Type()
)
tpNumUdpActiveFlowsPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlowsPeak.setStatus("current")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlowsPeak.setDescription("Indicates the peak value of tpNumUdpActiveFlows since the last time it was cleared or the system started.")
_TpNumUdpActiveFlowsPeakTime_Type = TimeTicks
_TpNumUdpActiveFlowsPeakTime_Object = MibTableColumn
tpNumUdpActiveFlowsPeakTime = _TpNumUdpActiveFlowsPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 13),
    _TpNumUdpActiveFlowsPeakTime_Type()
)
tpNumUdpActiveFlowsPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlowsPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlowsPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpNumUdpActiveFlowsPeakTime.setDescription("Indicates the time since the tpNumUdpActiveFlowsPeak value occurred.")


class _TpNumNonTcpUdpActiveFlows_Type(Unsigned32):
    """Custom type tpNumNonTcpUdpActiveFlows based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumNonTcpUdpActiveFlows_Type.__name__ = "Unsigned32"
_TpNumNonTcpUdpActiveFlows_Object = MibTableColumn
tpNumNonTcpUdpActiveFlows = _TpNumNonTcpUdpActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 14),
    _TpNumNonTcpUdpActiveFlows_Type()
)
tpNumNonTcpUdpActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlows.setDescription("Indicates the number of non TCP/UDP flows currently being handled by this traffic processor.")


class _TpNumNonTcpUdpActiveFlowsPeak_Type(Unsigned32):
    """Custom type tpNumNonTcpUdpActiveFlowsPeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpNumNonTcpUdpActiveFlowsPeak_Type.__name__ = "Unsigned32"
_TpNumNonTcpUdpActiveFlowsPeak_Object = MibTableColumn
tpNumNonTcpUdpActiveFlowsPeak = _TpNumNonTcpUdpActiveFlowsPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 15),
    _TpNumNonTcpUdpActiveFlowsPeak_Type()
)
tpNumNonTcpUdpActiveFlowsPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlowsPeak.setStatus("current")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlowsPeak.setDescription("Indicates the peak value of tpNumNonTcpUdpActiveFlows since the last time it was cleared or the system started.")
_TpNumNonTcpUdpActiveFlowsPeakTime_Type = TimeTicks
_TpNumNonTcpUdpActiveFlowsPeakTime_Object = MibTableColumn
tpNumNonTcpUdpActiveFlowsPeakTime = _TpNumNonTcpUdpActiveFlowsPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 16),
    _TpNumNonTcpUdpActiveFlowsPeakTime_Type()
)
tpNumNonTcpUdpActiveFlowsPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlowsPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlowsPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpNumNonTcpUdpActiveFlowsPeakTime.setDescription("Indicates the time since the tpNumNonTcpUdpActiveFlowsPeak value occurred.")


class _TpTotalNumBlockedPackets_Type(Unsigned32):
    """Custom type tpTotalNumBlockedPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumBlockedPackets_Type.__name__ = "Unsigned32"
_TpTotalNumBlockedPackets_Object = MibTableColumn
tpTotalNumBlockedPackets = _TpTotalNumBlockedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 17),
    _TpTotalNumBlockedPackets_Type()
)
tpTotalNumBlockedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumBlockedPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumBlockedPackets.setDescription("Indicates the accumulated number of packets discarded by this traffic processor according to application blocking rules.")


class _TpTotalNumBlockedFlows_Type(Unsigned32):
    """Custom type tpTotalNumBlockedFlows based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumBlockedFlows_Type.__name__ = "Unsigned32"
_TpTotalNumBlockedFlows_Object = MibTableColumn
tpTotalNumBlockedFlows = _TpTotalNumBlockedFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 18),
    _TpTotalNumBlockedFlows_Type()
)
tpTotalNumBlockedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumBlockedFlows.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumBlockedFlows.setDescription("Indicates the accumulated number of flows discarded by this traffic processor according to application blocking rules.")


class _TpTotalNumDiscardedPacketsDueToBwLimit_Type(Unsigned32):
    """Custom type tpTotalNumDiscardedPacketsDueToBwLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumDiscardedPacketsDueToBwLimit_Type.__name__ = "Unsigned32"
_TpTotalNumDiscardedPacketsDueToBwLimit_Object = MibTableColumn
tpTotalNumDiscardedPacketsDueToBwLimit = _TpTotalNumDiscardedPacketsDueToBwLimit_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 19),
    _TpTotalNumDiscardedPacketsDueToBwLimit_Type()
)
tpTotalNumDiscardedPacketsDueToBwLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumDiscardedPacketsDueToBwLimit.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumDiscardedPacketsDueToBwLimit.setDescription("Indicates the accumulated number of packets discarded by this traffic processor due to subscriber bandwidth limitations.")


class _TpTotalNumWredDiscardedPackets_Type(Unsigned32):
    """Custom type tpTotalNumWredDiscardedPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumWredDiscardedPackets_Type.__name__ = "Unsigned32"
_TpTotalNumWredDiscardedPackets_Object = MibTableColumn
tpTotalNumWredDiscardedPackets = _TpTotalNumWredDiscardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 20),
    _TpTotalNumWredDiscardedPackets_Type()
)
tpTotalNumWredDiscardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumWredDiscardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumWredDiscardedPackets.setDescription("Indicates the accumulated number of packets discarded by this traffic processor due to congestion in the queues.")


class _TpTotalNumFragments_Type(Unsigned32):
    """Custom type tpTotalNumFragments based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumFragments_Type.__name__ = "Unsigned32"
_TpTotalNumFragments_Object = MibTableColumn
tpTotalNumFragments = _TpTotalNumFragments_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 21),
    _TpTotalNumFragments_Type()
)
tpTotalNumFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumFragments.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumFragments.setDescription("Indicates the accumulated number of fragmented packets handled by this traffic processor.")


class _TpTotalNumNonIpPackets_Type(Unsigned32):
    """Custom type tpTotalNumNonIpPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumNonIpPackets_Type.__name__ = "Unsigned32"
_TpTotalNumNonIpPackets_Object = MibTableColumn
tpTotalNumNonIpPackets = _TpTotalNumNonIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 22),
    _TpTotalNumNonIpPackets_Type()
)
tpTotalNumNonIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumNonIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumNonIpPackets.setDescription("Indicates the accumulated number of non IP packets handled by this traffic processor.")


class _TpTotalNumIpCrcErrPackets_Type(Unsigned32):
    """Custom type tpTotalNumIpCrcErrPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumIpCrcErrPackets_Type.__name__ = "Unsigned32"
_TpTotalNumIpCrcErrPackets_Object = MibTableColumn
tpTotalNumIpCrcErrPackets = _TpTotalNumIpCrcErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 23),
    _TpTotalNumIpCrcErrPackets_Type()
)
tpTotalNumIpCrcErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumIpCrcErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumIpCrcErrPackets.setDescription("Indicates the accumulated number of packets with IP CRC error handled by this traffic processor.")


class _TpTotalNumIpLengthErrPackets_Type(Unsigned32):
    """Custom type tpTotalNumIpLengthErrPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumIpLengthErrPackets_Type.__name__ = "Unsigned32"
_TpTotalNumIpLengthErrPackets_Object = MibTableColumn
tpTotalNumIpLengthErrPackets = _TpTotalNumIpLengthErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 24),
    _TpTotalNumIpLengthErrPackets_Type()
)
tpTotalNumIpLengthErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumIpLengthErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumIpLengthErrPackets.setDescription("Indicates the accumulated number of packets with IP length error handled by this traffic processor.")


class _TpTotalNumIpBroadcastPackets_Type(Unsigned32):
    """Custom type tpTotalNumIpBroadcastPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumIpBroadcastPackets_Type.__name__ = "Unsigned32"
_TpTotalNumIpBroadcastPackets_Object = MibTableColumn
tpTotalNumIpBroadcastPackets = _TpTotalNumIpBroadcastPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 25),
    _TpTotalNumIpBroadcastPackets_Type()
)
tpTotalNumIpBroadcastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumIpBroadcastPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumIpBroadcastPackets.setDescription("Indicates the accumulated number of IP broadcast packets handled by this traffic processor.")


class _TpTotalNumTtlErrPackets_Type(Unsigned32):
    """Custom type tpTotalNumTtlErrPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumTtlErrPackets_Type.__name__ = "Unsigned32"
_TpTotalNumTtlErrPackets_Object = MibTableColumn
tpTotalNumTtlErrPackets = _TpTotalNumTtlErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 26),
    _TpTotalNumTtlErrPackets_Type()
)
tpTotalNumTtlErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumTtlErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumTtlErrPackets.setDescription("Indicates the accumulated number of packets with TTL error handled by this traffic processor.")


class _TpTotalNumTcpUdpCrcErrPackets_Type(Unsigned32):
    """Custom type tpTotalNumTcpUdpCrcErrPackets based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpTotalNumTcpUdpCrcErrPackets_Type.__name__ = "Unsigned32"
_TpTotalNumTcpUdpCrcErrPackets_Object = MibTableColumn
tpTotalNumTcpUdpCrcErrPackets = _TpTotalNumTcpUdpCrcErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 27),
    _TpTotalNumTcpUdpCrcErrPackets_Type()
)
tpTotalNumTcpUdpCrcErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpTotalNumTcpUdpCrcErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    tpTotalNumTcpUdpCrcErrPackets.setDescription("Indicates the accumulated number of TCP/UDP packets with CRC error handled by this traffic processor.")
_TpClearCountersTime_Type = TimeTicks
_TpClearCountersTime_Object = MibTableColumn
tpClearCountersTime = _TpClearCountersTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 28),
    _TpClearCountersTime_Type()
)
tpClearCountersTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tpClearCountersTime.setStatus("current")
if mibBuilder.loadTexts:
    tpClearCountersTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpClearCountersTime.setDescription("Indicates the time since the traffic processor statistics counters were last cleared. Writing a 0 to this object causes the traffic processor counters to be cleared.")


class _TpHandledPacketsRate_Type(Unsigned32):
    """Custom type tpHandledPacketsRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpHandledPacketsRate_Type.__name__ = "Unsigned32"
_TpHandledPacketsRate_Object = MibTableColumn
tpHandledPacketsRate = _TpHandledPacketsRate_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 29),
    _TpHandledPacketsRate_Type()
)
tpHandledPacketsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpHandledPacketsRate.setStatus("current")
if mibBuilder.loadTexts:
    tpHandledPacketsRate.setDescription("Indicates the rate in packets per second of the packets handled by this traffic processor.")


class _TpHandledPacketsRatePeak_Type(Unsigned32):
    """Custom type tpHandledPacketsRatePeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpHandledPacketsRatePeak_Type.__name__ = "Unsigned32"
_TpHandledPacketsRatePeak_Object = MibTableColumn
tpHandledPacketsRatePeak = _TpHandledPacketsRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 30),
    _TpHandledPacketsRatePeak_Type()
)
tpHandledPacketsRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpHandledPacketsRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    tpHandledPacketsRatePeak.setDescription("Indicates the peak value of tpHandledPacketsRate since the last time it was cleared or the system started.")
_TpHandledPacketsRatePeakTime_Type = TimeTicks
_TpHandledPacketsRatePeakTime_Object = MibTableColumn
tpHandledPacketsRatePeakTime = _TpHandledPacketsRatePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 31),
    _TpHandledPacketsRatePeakTime_Type()
)
tpHandledPacketsRatePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpHandledPacketsRatePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpHandledPacketsRatePeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpHandledPacketsRatePeakTime.setDescription("Indicates the time since the tpHandledPacketsRatePeak value occurred.")


class _TpHandledFlowsRate_Type(Unsigned32):
    """Custom type tpHandledFlowsRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpHandledFlowsRate_Type.__name__ = "Unsigned32"
_TpHandledFlowsRate_Object = MibTableColumn
tpHandledFlowsRate = _TpHandledFlowsRate_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 32),
    _TpHandledFlowsRate_Type()
)
tpHandledFlowsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpHandledFlowsRate.setStatus("current")
if mibBuilder.loadTexts:
    tpHandledFlowsRate.setDescription("Indicates the rate in flows opening per second of the flows handled by this traffic processor.")


class _TpHandledFlowsRatePeak_Type(Unsigned32):
    """Custom type tpHandledFlowsRatePeak based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_TpHandledFlowsRatePeak_Type.__name__ = "Unsigned32"
_TpHandledFlowsRatePeak_Object = MibTableColumn
tpHandledFlowsRatePeak = _TpHandledFlowsRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 33),
    _TpHandledFlowsRatePeak_Type()
)
tpHandledFlowsRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpHandledFlowsRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    tpHandledFlowsRatePeak.setDescription("Indicates the peak value of tpHandledFlowsRate since the last time it was cleared or the system started.")
_TpHandledFlowsRatePeakTime_Type = TimeTicks
_TpHandledFlowsRatePeakTime_Object = MibTableColumn
tpHandledFlowsRatePeakTime = _TpHandledFlowsRatePeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 34),
    _TpHandledFlowsRatePeakTime_Type()
)
tpHandledFlowsRatePeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpHandledFlowsRatePeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpHandledFlowsRatePeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpHandledFlowsRatePeakTime.setDescription("Indicates the time since the tpHandledFlowsRatePeakTime value occurred.")


class _TpCpuUtilization_Type(Integer32):
    """Custom type tpCpuUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_TpCpuUtilization_Type.__name__ = "Integer32"
_TpCpuUtilization_Object = MibTableColumn
tpCpuUtilization = _TpCpuUtilization_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 35),
    _TpCpuUtilization_Type()
)
tpCpuUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpCpuUtilization.setStatus("current")
if mibBuilder.loadTexts:
    tpCpuUtilization.setDescription("Indicates the percentage of CPU utilization, updated once every 2 minutes.")


class _TpCpuUtilizationPeak_Type(Integer32):
    """Custom type tpCpuUtilizationPeak based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_TpCpuUtilizationPeak_Type.__name__ = "Integer32"
_TpCpuUtilizationPeak_Object = MibTableColumn
tpCpuUtilizationPeak = _TpCpuUtilizationPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 36),
    _TpCpuUtilizationPeak_Type()
)
tpCpuUtilizationPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpCpuUtilizationPeak.setStatus("current")
if mibBuilder.loadTexts:
    tpCpuUtilizationPeak.setDescription("Indicates the peak value of tpCpuUtilization since the last time it was cleared or the system started.")
_TpCpuUtilizationPeakTime_Type = TimeTicks
_TpCpuUtilizationPeakTime_Object = MibTableColumn
tpCpuUtilizationPeakTime = _TpCpuUtilizationPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 37),
    _TpCpuUtilizationPeakTime_Type()
)
tpCpuUtilizationPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpCpuUtilizationPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpCpuUtilizationPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpCpuUtilizationPeakTime.setDescription("Indicates the time since the tpCpuUtilizationPeak value occurred.")


class _TpFlowsCapacityUtilization_Type(Integer32):
    """Custom type tpFlowsCapacityUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_TpFlowsCapacityUtilization_Type.__name__ = "Integer32"
_TpFlowsCapacityUtilization_Object = MibTableColumn
tpFlowsCapacityUtilization = _TpFlowsCapacityUtilization_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 38),
    _TpFlowsCapacityUtilization_Type()
)
tpFlowsCapacityUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilization.setStatus("current")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilization.setDescription("Indicates the percentage of flows capacity utilization.")


class _TpFlowsCapacityUtilizationPeak_Type(Integer32):
    """Custom type tpFlowsCapacityUtilizationPeak based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_TpFlowsCapacityUtilizationPeak_Type.__name__ = "Integer32"
_TpFlowsCapacityUtilizationPeak_Object = MibTableColumn
tpFlowsCapacityUtilizationPeak = _TpFlowsCapacityUtilizationPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 39),
    _TpFlowsCapacityUtilizationPeak_Type()
)
tpFlowsCapacityUtilizationPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilizationPeak.setStatus("current")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilizationPeak.setDescription("Indicates the peak value of tpFlowsCapacityUtilization since the last time it was cleared or the system started.")
_TpFlowsCapacityUtilizationPeakTime_Type = TimeTicks
_TpFlowsCapacityUtilizationPeakTime_Object = MibTableColumn
tpFlowsCapacityUtilizationPeakTime = _TpFlowsCapacityUtilizationPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 40),
    _TpFlowsCapacityUtilizationPeakTime_Type()
)
tpFlowsCapacityUtilizationPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilizationPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilizationPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    tpFlowsCapacityUtilizationPeakTime.setDescription("Indicates the time since the tpFlowsCapacityUtilizationPeak value occurred.")


class _TpServiceLoss_Type(Integer32):
    """Custom type tpServiceLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_TpServiceLoss_Type.__name__ = "Integer32"
_TpServiceLoss_Object = MibTableColumn
tpServiceLoss = _TpServiceLoss_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 9, 1, 1, 41),
    _TpServiceLoss_Type()
)
tpServiceLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tpServiceLoss.setStatus("current")
if mibBuilder.loadTexts:
    tpServiceLoss.setDescription("Indicates the relative amount of service loss in this traffic Processor, in units of 0.001%, since last reboot or last time this counter was cleared.")
_PportGrp_ObjectIdentity = ObjectIdentity
pportGrp = _PportGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10)
)
_PportTable_Object = MibTable
pportTable = _PportTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1)
)
if mibBuilder.loadTexts:
    pportTable.setStatus("current")
if mibBuilder.loadTexts:
    pportTable.setDescription("A list of port entries. The number of entries is determined by the number of modules in the chassis and the number of ports on each module.")
_PportEntry_Object = MibTableRow
pportEntry = _PportEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1)
)
pportEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pportModuleIndex"),
    (0, "PCUBE-SE-MIB", "pportIndex"),
)
if mibBuilder.loadTexts:
    pportEntry.setStatus("current")
if mibBuilder.loadTexts:
    pportEntry.setDescription("Entry containing information for a particular port on a module.")


class _PportModuleIndex_Type(Integer32):
    """Custom type pportModuleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PportModuleIndex_Type.__name__ = "Integer32"
_PportModuleIndex_Object = MibTableColumn
pportModuleIndex = _PportModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 1),
    _PportModuleIndex_Type()
)
pportModuleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    pportModuleIndex.setDescription("An index value that uniquely identifies the module where this port is located.")


class _PportIndex_Type(Integer32):
    """Custom type pportIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PportIndex_Type.__name__ = "Integer32"
_PportIndex_Object = MibTableColumn
pportIndex = _PportIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 2),
    _PportIndex_Type()
)
pportIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportIndex.setStatus("current")
if mibBuilder.loadTexts:
    pportIndex.setDescription("An index value that uniquely identifies this port within a module. The value is determined by the location of the port on the module. Valid entries are 1 to the value of moduleNumPorts for this module.")


class _PportType_Type(Integer32):
    """Custom type pportType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              11,
              15,
              28)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("e100BaseTX", 11),
          ("e1000BaseT", 15),
          ("e1000BaseSX", 28))
    )


_PportType_Type.__name__ = "Integer32"
_PportType_Object = MibTableColumn
pportType = _PportType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 3),
    _PportType_Type()
)
pportType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportType.setStatus("current")
if mibBuilder.loadTexts:
    pportType.setDescription("The type of physical layer medium dependent interface on the port.")


class _PportNumTxQueues_Type(Integer32):
    """Custom type pportNumTxQueues based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PportNumTxQueues_Type.__name__ = "Integer32"
_PportNumTxQueues_Object = MibTableColumn
pportNumTxQueues = _PportNumTxQueues_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 4),
    _PportNumTxQueues_Type()
)
pportNumTxQueues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportNumTxQueues.setStatus("current")
if mibBuilder.loadTexts:
    pportNumTxQueues.setDescription("The number of transmit queues supported by this port.")


class _PportIfIndex_Type(Integer32):
    """Custom type pportIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PportIfIndex_Type.__name__ = "Integer32"
_PportIfIndex_Object = MibTableColumn
pportIfIndex = _PportIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 5),
    _PportIfIndex_Type()
)
pportIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pportIfIndex.setDescription("The value of the instance of the ifIndex object, defined in MIB-II, for this port.")


class _PportAdminSpeed_Type(Integer32):
    """Custom type pportAdminSpeed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              10000000,
              100000000,
              1000000000)
        )
    )
    namedValues = NamedValues(
        *(("autoNegotiation", 1),
          ("s10000000", 10000000),
          ("s100000000", 100000000),
          ("s1000000000", 1000000000))
    )


_PportAdminSpeed_Type.__name__ = "Integer32"
_PportAdminSpeed_Object = MibTableColumn
pportAdminSpeed = _PportAdminSpeed_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 6),
    _PportAdminSpeed_Type()
)
pportAdminSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportAdminSpeed.setStatus("current")
if mibBuilder.loadTexts:
    pportAdminSpeed.setDescription("The desired speed of the port. The current operational speed of the port can be determined from ifSpeed.")


class _PportAdminDuplex_Type(Integer32):
    """Custom type pportAdminDuplex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4)
        )
    )
    namedValues = NamedValues(
        *(("half", 1),
          ("full", 2),
          ("auto", 4))
    )


_PportAdminDuplex_Type.__name__ = "Integer32"
_PportAdminDuplex_Object = MibTableColumn
pportAdminDuplex = _PportAdminDuplex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 7),
    _PportAdminDuplex_Type()
)
pportAdminDuplex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportAdminDuplex.setStatus("current")
if mibBuilder.loadTexts:
    pportAdminDuplex.setDescription("The desired duplex of the port.")


class _PportOperDuplex_Type(Integer32):
    """Custom type pportOperDuplex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("half", 1),
          ("full", 2))
    )


_PportOperDuplex_Type.__name__ = "Integer32"
_PportOperDuplex_Object = MibTableColumn
pportOperDuplex = _PportOperDuplex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 8),
    _PportOperDuplex_Type()
)
pportOperDuplex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportOperDuplex.setStatus("current")
if mibBuilder.loadTexts:
    pportOperDuplex.setDescription("Indicates whether the port is operating in half-duplex or full-duplex.")


class _PportLinkIndex_Type(Integer32):
    """Custom type pportLinkIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_PportLinkIndex_Type.__name__ = "Integer32"
_PportLinkIndex_Object = MibTableColumn
pportLinkIndex = _PportLinkIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 9),
    _PportLinkIndex_Type()
)
pportLinkIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportLinkIndex.setStatus("current")
if mibBuilder.loadTexts:
    pportLinkIndex.setDescription("Indicates the linkIndex of the link that this port belongs to. Value of 0 indicates that this port is not associated with any link. Value of -1 indicates that this port is associated to multiple links.")


class _PportOperStatus_Type(Integer32):
    """Custom type pportOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("reflectionForcingDown", 3),
          ("redundancyForcingDown", 4),
          ("otherDown", 5))
    )


_PportOperStatus_Type.__name__ = "Integer32"
_PportOperStatus_Object = MibTableColumn
pportOperStatus = _PportOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 10, 1, 1, 10),
    _PportOperStatus_Type()
)
pportOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pportOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pportOperStatus.setDescription("Indicates the status of the port and if the port is down indicates the reason.")
_TxQueuesGrp_ObjectIdentity = ObjectIdentity
txQueuesGrp = _TxQueuesGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11)
)
_TxQueuesTable_Object = MibTable
txQueuesTable = _TxQueuesTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1)
)
if mibBuilder.loadTexts:
    txQueuesTable.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesTable.setDescription("This table consists of information on the SCE's transmit queues.")
_TxQueuesEntry_Object = MibTableRow
txQueuesEntry = _TxQueuesEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1)
)
txQueuesEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "txQueuesModuleIndex"),
    (0, "PCUBE-SE-MIB", "txQueuesPortIndex"),
    (0, "PCUBE-SE-MIB", "txQueuesQueueIndex"),
)
if mibBuilder.loadTexts:
    txQueuesEntry.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesEntry.setDescription("A txQueuesTable entry.")


class _TxQueuesModuleIndex_Type(Integer32):
    """Custom type txQueuesModuleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TxQueuesModuleIndex_Type.__name__ = "Integer32"
_TxQueuesModuleIndex_Object = MibTableColumn
txQueuesModuleIndex = _TxQueuesModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 1),
    _TxQueuesModuleIndex_Type()
)
txQueuesModuleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesModuleIndex.setDescription("An index value that uniquely identifies the module where this queue is located.")


class _TxQueuesPortIndex_Type(Integer32):
    """Custom type txQueuesPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TxQueuesPortIndex_Type.__name__ = "Integer32"
_TxQueuesPortIndex_Object = MibTableColumn
txQueuesPortIndex = _TxQueuesPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 2),
    _TxQueuesPortIndex_Type()
)
txQueuesPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesPortIndex.setDescription("An index value that uniquely identifies the port where this queue is located.")


class _TxQueuesQueueIndex_Type(Integer32):
    """Custom type txQueuesQueueIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TxQueuesQueueIndex_Type.__name__ = "Integer32"
_TxQueuesQueueIndex_Object = MibTableColumn
txQueuesQueueIndex = _TxQueuesQueueIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 3),
    _TxQueuesQueueIndex_Type()
)
txQueuesQueueIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesQueueIndex.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesQueueIndex.setDescription("An index value that uniquely identifies this queue within a port. The value is determined by the location of the queue on the port. Valid entries are 1 to the value of portNumTxQueues for this module.")
_TxQueuesDescription_Type = SnmpAdminString
_TxQueuesDescription_Object = MibTableColumn
txQueuesDescription = _TxQueuesDescription_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 4),
    _TxQueuesDescription_Type()
)
txQueuesDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesDescription.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesDescription.setDescription("Description of the transmit queue.")


class _TxQueuesBandwidth_Type(Integer32):
    """Custom type txQueuesBandwidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000000),
    )


_TxQueuesBandwidth_Type.__name__ = "Integer32"
_TxQueuesBandwidth_Object = MibTableColumn
txQueuesBandwidth = _TxQueuesBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 5),
    _TxQueuesBandwidth_Type()
)
txQueuesBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesBandwidth.setDescription("The bandwidth in L1 kbps configured for this queue.")


class _TxQueuesUtilization_Type(Integer32):
    """Custom type txQueuesUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_TxQueuesUtilization_Type.__name__ = "Integer32"
_TxQueuesUtilization_Object = MibTableColumn
txQueuesUtilization = _TxQueuesUtilization_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 6),
    _TxQueuesUtilization_Type()
)
txQueuesUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesUtilization.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesUtilization.setDescription("The percentage of bandwidth utilization relative to the configured rate.")


class _TxQueuesUtilizationPeak_Type(Integer32):
    """Custom type txQueuesUtilizationPeak based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_TxQueuesUtilizationPeak_Type.__name__ = "Integer32"
_TxQueuesUtilizationPeak_Object = MibTableColumn
txQueuesUtilizationPeak = _TxQueuesUtilizationPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 7),
    _TxQueuesUtilizationPeak_Type()
)
txQueuesUtilizationPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesUtilizationPeak.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesUtilizationPeak.setDescription("Indicates the peak value of txQueuesUtilization since the last time it was cleared or the system started.")
_TxQueuesUtilizationPeakTime_Type = TimeTicks
_TxQueuesUtilizationPeakTime_Object = MibTableColumn
txQueuesUtilizationPeakTime = _TxQueuesUtilizationPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 8),
    _TxQueuesUtilizationPeakTime_Type()
)
txQueuesUtilizationPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesUtilizationPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesUtilizationPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    txQueuesUtilizationPeakTime.setDescription("Indicates the time since the txQueuesUtilizationPeak value occurred.")
_TxQueuesClearCountersTime_Type = TimeTicks
_TxQueuesClearCountersTime_Object = MibTableColumn
txQueuesClearCountersTime = _TxQueuesClearCountersTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 9),
    _TxQueuesClearCountersTime_Type()
)
txQueuesClearCountersTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    txQueuesClearCountersTime.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesClearCountersTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    txQueuesClearCountersTime.setDescription("Indicates the time since the TX queues statistics counters were last cleared. Writing a 0 to this object causes the TX queues counters to be cleared.")
_TxQueuesDroppedBytes_Type = Counter64
_TxQueuesDroppedBytes_Object = MibTableColumn
txQueuesDroppedBytes = _TxQueuesDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 11, 1, 1, 10),
    _TxQueuesDroppedBytes_Type()
)
txQueuesDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    txQueuesDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    txQueuesDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    txQueuesDroppedBytes.setDescription("Amount of dropped L3 bytes. This is valid only if the system is configured to count dropped bytes per TX queue.")
_GlobalControllersGrp_ObjectIdentity = ObjectIdentity
globalControllersGrp = _GlobalControllersGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12)
)
_GlobalControllersTable_Object = MibTable
globalControllersTable = _GlobalControllersTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1)
)
if mibBuilder.loadTexts:
    globalControllersTable.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersTable.setDescription("This table consists of information on the SCE's Global Controllers. note: the globalControllersIndex and the SCE CLI configuration index have a offset of one i.e. 1 in the MIB refers to 0 in the CLI.")
_GlobalControllersEntry_Object = MibTableRow
globalControllersEntry = _GlobalControllersEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1)
)
globalControllersEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "globalControllersModuleIndex"),
    (0, "PCUBE-SE-MIB", "globalControllersPortIndex"),
    (0, "PCUBE-SE-MIB", "globalControllersIndex"),
)
if mibBuilder.loadTexts:
    globalControllersEntry.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersEntry.setDescription("A globalControllersTable entry.")


class _GlobalControllersModuleIndex_Type(Integer32):
    """Custom type globalControllersModuleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_GlobalControllersModuleIndex_Type.__name__ = "Integer32"
_GlobalControllersModuleIndex_Object = MibTableColumn
globalControllersModuleIndex = _GlobalControllersModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 1),
    _GlobalControllersModuleIndex_Type()
)
globalControllersModuleIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersModuleIndex.setDescription("An index value that uniquely identifies the module where this controller is located.")


class _GlobalControllersPortIndex_Type(Integer32):
    """Custom type globalControllersPortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_GlobalControllersPortIndex_Type.__name__ = "Integer32"
_GlobalControllersPortIndex_Object = MibTableColumn
globalControllersPortIndex = _GlobalControllersPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 2),
    _GlobalControllersPortIndex_Type()
)
globalControllersPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersPortIndex.setDescription("An index value that uniquely identifies the port where this controller is located.")


class _GlobalControllersIndex_Type(Integer32):
    """Custom type globalControllersIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_GlobalControllersIndex_Type.__name__ = "Integer32"
_GlobalControllersIndex_Object = MibTableColumn
globalControllersIndex = _GlobalControllersIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 3),
    _GlobalControllersIndex_Type()
)
globalControllersIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersIndex.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersIndex.setDescription("An index value that uniquely identifies this controller within a port.")
_GlobalControllersDescription_Type = SnmpAdminString
_GlobalControllersDescription_Object = MibTableColumn
globalControllersDescription = _GlobalControllersDescription_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 4),
    _GlobalControllersDescription_Type()
)
globalControllersDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersDescription.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersDescription.setDescription("Description of the controller.")


class _GlobalControllersBandwidth_Type(Integer32):
    """Custom type globalControllersBandwidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000000),
    )


_GlobalControllersBandwidth_Type.__name__ = "Integer32"
_GlobalControllersBandwidth_Object = MibTableColumn
globalControllersBandwidth = _GlobalControllersBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 5),
    _GlobalControllersBandwidth_Type()
)
globalControllersBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersBandwidth.setUnits("Kbps")
if mibBuilder.loadTexts:
    globalControllersBandwidth.setDescription("The L1 bandwidth configured for this controller.")


class _GlobalControllersUtilization_Type(Integer32):
    """Custom type globalControllersUtilization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_GlobalControllersUtilization_Type.__name__ = "Integer32"
_GlobalControllersUtilization_Object = MibTableColumn
globalControllersUtilization = _GlobalControllersUtilization_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 6),
    _GlobalControllersUtilization_Type()
)
globalControllersUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersUtilization.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersUtilization.setDescription("The percentage of bandwidth utilization relative to the configured rate.")


class _GlobalControllersUtilizationPeak_Type(Integer32):
    """Custom type globalControllersUtilizationPeak based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_GlobalControllersUtilizationPeak_Type.__name__ = "Integer32"
_GlobalControllersUtilizationPeak_Object = MibTableColumn
globalControllersUtilizationPeak = _GlobalControllersUtilizationPeak_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 7),
    _GlobalControllersUtilizationPeak_Type()
)
globalControllersUtilizationPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersUtilizationPeak.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersUtilizationPeak.setDescription("Indicates the peak value of globalControllersUtilization since the last time it was cleared or the system started.")
_GlobalControllersUtilizationPeakTime_Type = TimeTicks
_GlobalControllersUtilizationPeakTime_Object = MibTableColumn
globalControllersUtilizationPeakTime = _GlobalControllersUtilizationPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 8),
    _GlobalControllersUtilizationPeakTime_Type()
)
globalControllersUtilizationPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersUtilizationPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersUtilizationPeakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    globalControllersUtilizationPeakTime.setDescription("Indicates the time since the globalControllersUtilizationPeak value occurred.")
_GlobalControllersClearCountersTime_Type = TimeTicks
_GlobalControllersClearCountersTime_Object = MibTableColumn
globalControllersClearCountersTime = _GlobalControllersClearCountersTime_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 9),
    _GlobalControllersClearCountersTime_Type()
)
globalControllersClearCountersTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    globalControllersClearCountersTime.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersClearCountersTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    globalControllersClearCountersTime.setDescription("Indicates the time since the controllers statistics counters were last cleared. Writing a 0 to this object causes the controllers counters to be cleared.")
_GlobalControllersDroppedBytes_Type = Counter64
_GlobalControllersDroppedBytes_Object = MibTableColumn
globalControllersDroppedBytes = _GlobalControllersDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 12, 1, 1, 10),
    _GlobalControllersDroppedBytes_Type()
)
globalControllersDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalControllersDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    globalControllersDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    globalControllersDroppedBytes.setDescription("Amount of L3 dropped bytes. This is valid only if the system is configured to count dropped bytes per global controller.")
_ApplicationGrp_ObjectIdentity = ObjectIdentity
applicationGrp = _ApplicationGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13)
)
_AppInfoTable_Object = MibTable
appInfoTable = _AppInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 1)
)
if mibBuilder.loadTexts:
    appInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    appInfoTable.setDescription("This table consists of information on the SCE's application.")
_AppInfoEntry_Object = MibTableRow
appInfoEntry = _AppInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 1, 1)
)
appInfoEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
)
if mibBuilder.loadTexts:
    appInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    appInfoEntry.setDescription("A appInfoTable entry.")
_AppName_Type = SnmpAdminString
_AppName_Object = MibTableColumn
appName = _AppName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 1, 1, 1),
    _AppName_Type()
)
appName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    appName.setStatus("current")
if mibBuilder.loadTexts:
    appName.setDescription("The application name.")
_AppDescription_Type = SnmpAdminString
_AppDescription_Object = MibTableColumn
appDescription = _AppDescription_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 1, 1, 2),
    _AppDescription_Type()
)
appDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    appDescription.setStatus("current")
if mibBuilder.loadTexts:
    appDescription.setDescription("The application description.")
_AppVersion_Type = SnmpAdminString
_AppVersion_Object = MibTableColumn
appVersion = _AppVersion_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 1, 1, 3),
    _AppVersion_Type()
)
appVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    appVersion.setStatus("current")
if mibBuilder.loadTexts:
    appVersion.setDescription("The application version.")
_AppPropertiesTable_Object = MibTable
appPropertiesTable = _AppPropertiesTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 2)
)
if mibBuilder.loadTexts:
    appPropertiesTable.setStatus("current")
if mibBuilder.loadTexts:
    appPropertiesTable.setDescription("The application properties table provides the list of properties available for the application. The table is cleared when the application is unloaded.")
_AppPropertiesEntry_Object = MibTableRow
appPropertiesEntry = _AppPropertiesEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 2, 1)
)
appPropertiesEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "apIndex"),
)
if mibBuilder.loadTexts:
    appPropertiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    appPropertiesEntry.setDescription("A appPropertiesTable entry.")


class _ApIndex_Type(Integer32):
    """Custom type apIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_ApIndex_Type.__name__ = "Integer32"
_ApIndex_Object = MibTableColumn
apIndex = _ApIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 2, 1, 1),
    _ApIndex_Type()
)
apIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apIndex.setStatus("current")
if mibBuilder.loadTexts:
    apIndex.setDescription("An index value that uniquely identify the property.")


class _ApName_Type(SnmpAdminString):
    """Custom type apName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_ApName_Type.__name__ = "SnmpAdminString"
_ApName_Object = MibTableColumn
apName = _ApName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 2, 1, 2),
    _ApName_Type()
)
apName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apName.setStatus("current")
if mibBuilder.loadTexts:
    apName.setDescription("Application property name. Property can be either scalar or array type.")
_ApType_Type = SnmpAdminString
_ApType_Object = MibTableColumn
apType = _ApType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 2, 1, 3),
    _ApType_Type()
)
apType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apType.setStatus("current")
if mibBuilder.loadTexts:
    apType.setDescription("Application property type.")
_AppPropertiesValueTable_Object = MibTable
appPropertiesValueTable = _AppPropertiesValueTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3)
)
if mibBuilder.loadTexts:
    appPropertiesValueTable.setStatus("current")
if mibBuilder.loadTexts:
    appPropertiesValueTable.setDescription("The applications properties value table is used to provide specific values for the applications properties. An entry must be created by setting the entry's apvRowStatus object with createAndGo (4) before setting the name of the property requested. To specify the property set the apvPropertyName objects. The apvPropertyName must be one of the properties from the appPropertiesTable. To remove an entry set the apvRowStatus object with destroy (6). To poll the application property, poll the apvPropertyStringValue, apvPropertyUintValue, or apvPropertyCounter64Value object. The table is cleared when the application is unloaded.")
_AppPropertiesValueEntry_Object = MibTableRow
appPropertiesValueEntry = _AppPropertiesValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1)
)
appPropertiesValueEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "apvIndex"),
)
if mibBuilder.loadTexts:
    appPropertiesValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    appPropertiesValueEntry.setDescription("A appPropertiesValueTable entry.")


class _ApvIndex_Type(Integer32):
    """Custom type apvIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_ApvIndex_Type.__name__ = "Integer32"
_ApvIndex_Object = MibTableColumn
apvIndex = _ApvIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1, 1),
    _ApvIndex_Type()
)
apvIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    apvIndex.setStatus("current")
if mibBuilder.loadTexts:
    apvIndex.setDescription("Index to the table.")


class _ApvPropertyName_Type(SnmpAdminString):
    """Custom type apvPropertyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_ApvPropertyName_Type.__name__ = "SnmpAdminString"
_ApvPropertyName_Object = MibTableColumn
apvPropertyName = _ApvPropertyName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1, 2),
    _ApvPropertyName_Type()
)
apvPropertyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    apvPropertyName.setStatus("current")
if mibBuilder.loadTexts:
    apvPropertyName.setDescription("A name that uniquely identifies the application property. Array type properties may be accessed each element at a time in C like format, e.g. x[1], or y[1][2].")
_ApvRowStatus_Type = RowStatus
_ApvRowStatus_Object = MibTableColumn
apvRowStatus = _ApvRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1, 3),
    _ApvRowStatus_Type()
)
apvRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    apvRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    apvRowStatus.setDescription("This object controls creation of a table entry.")


class _ApvPropertyStringValue_Type(SnmpAdminString):
    """Custom type apvPropertyStringValue based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_ApvPropertyStringValue_Type.__name__ = "SnmpAdminString"
_ApvPropertyStringValue_Object = MibTableColumn
apvPropertyStringValue = _ApvPropertyStringValue_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1, 4),
    _ApvPropertyStringValue_Type()
)
apvPropertyStringValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apvPropertyStringValue.setStatus("current")
if mibBuilder.loadTexts:
    apvPropertyStringValue.setDescription("The value of the application property in display string format.")


class _ApvPropertyUintValue_Type(Unsigned32):
    """Custom type apvPropertyUintValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_ApvPropertyUintValue_Type.__name__ = "Unsigned32"
_ApvPropertyUintValue_Object = MibTableColumn
apvPropertyUintValue = _ApvPropertyUintValue_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1, 5),
    _ApvPropertyUintValue_Type()
)
apvPropertyUintValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apvPropertyUintValue.setStatus("current")
if mibBuilder.loadTexts:
    apvPropertyUintValue.setDescription("The value of the application property in unsigned integer. If the property can't be casted to unsigned integer this object returns zero.")
_ApvPropertyCounter64Value_Type = Counter64
_ApvPropertyCounter64Value_Object = MibTableColumn
apvPropertyCounter64Value = _ApvPropertyCounter64Value_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 13, 3, 1, 6),
    _ApvPropertyCounter64Value_Type()
)
apvPropertyCounter64Value.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    apvPropertyCounter64Value.setStatus("current")
if mibBuilder.loadTexts:
    apvPropertyCounter64Value.setDescription("The value of the application property in Counter64 format. If the property can't be casted to Counter64, getting this object returns zero.")
_TrafficCountersGrp_ObjectIdentity = ObjectIdentity
trafficCountersGrp = _TrafficCountersGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14)
)
_TrafficCountersTable_Object = MibTable
trafficCountersTable = _TrafficCountersTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14, 1)
)
if mibBuilder.loadTexts:
    trafficCountersTable.setStatus("current")
if mibBuilder.loadTexts:
    trafficCountersTable.setDescription("The Traffic counters table provides information regarding the value of different the traffic counters.")
_TrafficCountersEntry_Object = MibTableRow
trafficCountersEntry = _TrafficCountersEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14, 1, 1)
)
trafficCountersEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "trafficCounterIndex"),
)
if mibBuilder.loadTexts:
    trafficCountersEntry.setStatus("current")
if mibBuilder.loadTexts:
    trafficCountersEntry.setDescription("Entry containing information about a traffic counter.")


class _TrafficCounterIndex_Type(Integer32):
    """Custom type trafficCounterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_TrafficCounterIndex_Type.__name__ = "Integer32"
_TrafficCounterIndex_Object = MibTableColumn
trafficCounterIndex = _TrafficCounterIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14, 1, 1, 1),
    _TrafficCounterIndex_Type()
)
trafficCounterIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    trafficCounterIndex.setStatus("current")
if mibBuilder.loadTexts:
    trafficCounterIndex.setDescription("An index value that uniquely identifies the counter.")
_TrafficCounterValue_Type = Counter64
_TrafficCounterValue_Object = MibTableColumn
trafficCounterValue = _TrafficCounterValue_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14, 1, 1, 2),
    _TrafficCounterValue_Type()
)
trafficCounterValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    trafficCounterValue.setStatus("current")
if mibBuilder.loadTexts:
    trafficCounterValue.setDescription("A 64 bit counter value.")
_TrafficCounterName_Type = SnmpAdminString
_TrafficCounterName_Object = MibTableColumn
trafficCounterName = _TrafficCounterName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14, 1, 1, 3),
    _TrafficCounterName_Type()
)
trafficCounterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    trafficCounterName.setStatus("current")
if mibBuilder.loadTexts:
    trafficCounterName.setDescription("The name given to this counter.")


class _TrafficCounterType_Type(Integer32):
    """Custom type trafficCounterType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("bytes", 2),
          ("packets", 3))
    )


_TrafficCounterType_Type.__name__ = "Integer32"
_TrafficCounterType_Object = MibTableColumn
trafficCounterType = _TrafficCounterType_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 14, 1, 1, 4),
    _TrafficCounterType_Type()
)
trafficCounterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    trafficCounterType.setStatus("current")
if mibBuilder.loadTexts:
    trafficCounterType.setDescription("Defines whether there the traffic counters counts by 'packets(3)' or by 'bytes(2)'.")
_AttackGrp_ObjectIdentity = ObjectIdentity
attackGrp = _AttackGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15)
)
_AttackTypeTable_Object = MibTable
attackTypeTable = _AttackTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1)
)
if mibBuilder.loadTexts:
    attackTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeTable.setDescription("The Attack type table provides information regarding detected attacks, aggregated by attack type.")
_AttackTypeEntry_Object = MibTableRow
attackTypeEntry = _AttackTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1)
)
attackTypeEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "attackTypeIndex"),
)
if mibBuilder.loadTexts:
    attackTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeEntry.setDescription("Entry containing aggregated information about attacks of a given type.")


class _AttackTypeIndex_Type(Integer32):
    """Custom type attackTypeIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_AttackTypeIndex_Type.__name__ = "Integer32"
_AttackTypeIndex_Object = MibTableColumn
attackTypeIndex = _AttackTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1, 1),
    _AttackTypeIndex_Type()
)
attackTypeIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    attackTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeIndex.setDescription("An index value that uniquely identifies the attack type.")
_AttackTypeName_Type = SnmpAdminString
_AttackTypeName_Object = MibTableColumn
attackTypeName = _AttackTypeName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1, 2),
    _AttackTypeName_Type()
)
attackTypeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    attackTypeName.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeName.setDescription("The name of this attack type.")


class _AttackTypeCurrentNumAttacks_Type(Unsigned32):
    """Custom type attackTypeCurrentNumAttacks based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_AttackTypeCurrentNumAttacks_Type.__name__ = "Unsigned32"
_AttackTypeCurrentNumAttacks_Object = MibTableColumn
attackTypeCurrentNumAttacks = _AttackTypeCurrentNumAttacks_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1, 3),
    _AttackTypeCurrentNumAttacks_Type()
)
attackTypeCurrentNumAttacks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    attackTypeCurrentNumAttacks.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeCurrentNumAttacks.setDescription("The current amount of attacks detected of this type.")


class _AttackTypeTotalNumAttacks_Type(Unsigned32):
    """Custom type attackTypeTotalNumAttacks based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_AttackTypeTotalNumAttacks_Type.__name__ = "Unsigned32"
_AttackTypeTotalNumAttacks_Object = MibTableColumn
attackTypeTotalNumAttacks = _AttackTypeTotalNumAttacks_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1, 4),
    _AttackTypeTotalNumAttacks_Type()
)
attackTypeTotalNumAttacks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    attackTypeTotalNumAttacks.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeTotalNumAttacks.setDescription("The total amount of attacks detected of this type since last clear.")
_AttackTypeTotalNumFlows_Type = Counter64
_AttackTypeTotalNumFlows_Object = MibTableColumn
attackTypeTotalNumFlows = _AttackTypeTotalNumFlows_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1, 5),
    _AttackTypeTotalNumFlows_Type()
)
attackTypeTotalNumFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    attackTypeTotalNumFlows.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeTotalNumFlows.setDescription("The total amount of flows in attacks detected of this type since last clear.")


class _AttackTypeTotalNumSeconds_Type(Unsigned32):
    """Custom type attackTypeTotalNumSeconds based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_AttackTypeTotalNumSeconds_Type.__name__ = "Unsigned32"
_AttackTypeTotalNumSeconds_Object = MibTableColumn
attackTypeTotalNumSeconds = _AttackTypeTotalNumSeconds_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 15, 1, 1, 6),
    _AttackTypeTotalNumSeconds_Type()
)
attackTypeTotalNumSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    attackTypeTotalNumSeconds.setStatus("current")
if mibBuilder.loadTexts:
    attackTypeTotalNumSeconds.setUnits("Seconds")
if mibBuilder.loadTexts:
    attackTypeTotalNumSeconds.setDescription("The total duration of attacks detected of this type since last clear.")
_VasTrafficForwardingGrp_ObjectIdentity = ObjectIdentity
vasTrafficForwardingGrp = _VasTrafficForwardingGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16)
)
_VasServerTable_Object = MibTable
vasServerTable = _VasServerTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16, 1)
)
if mibBuilder.loadTexts:
    vasServerTable.setStatus("current")
if mibBuilder.loadTexts:
    vasServerTable.setDescription("The VAS server Table provides information on each VAS server operational status.")
_VasServerEntry_Object = MibTableRow
vasServerEntry = _VasServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16, 1, 1)
)
vasServerEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "vasServerIndex"),
)
if mibBuilder.loadTexts:
    vasServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    vasServerEntry.setDescription("Entry containing information about VAS server status.")


class _VasServerIndex_Type(Integer32):
    """Custom type vasServerIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VasServerIndex_Type.__name__ = "Integer32"
_VasServerIndex_Object = MibTableColumn
vasServerIndex = _VasServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16, 1, 1, 1),
    _VasServerIndex_Type()
)
vasServerIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vasServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    vasServerIndex.setDescription("An index value that uniquely identifies a VAS server.")


class _VasServerId_Type(Integer32):
    """Custom type vasServerId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VasServerId_Type.__name__ = "Integer32"
_VasServerId_Object = MibTableColumn
vasServerId = _VasServerId_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16, 1, 1, 2),
    _VasServerId_Type()
)
vasServerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vasServerId.setStatus("current")
if mibBuilder.loadTexts:
    vasServerId.setDescription("The ID of the VAS server.")


class _VasServerAdminStatus_Type(Integer32):
    """Custom type vasServerAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("down", 3))
    )


_VasServerAdminStatus_Type.__name__ = "Integer32"
_VasServerAdminStatus_Object = MibTableColumn
vasServerAdminStatus = _VasServerAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16, 1, 1, 3),
    _VasServerAdminStatus_Type()
)
vasServerAdminStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vasServerAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    vasServerAdminStatus.setDescription("Indicates only the administrative status of the VAS sever, in order to activate a server it should be also configured with a VLAN and a group.")


class _VasServerOperStatus_Type(Integer32):
    """Custom type vasServerOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("down", 3))
    )


_VasServerOperStatus_Type.__name__ = "Integer32"
_VasServerOperStatus_Object = MibTableColumn
vasServerOperStatus = _VasServerOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 16, 1, 1, 4),
    _VasServerOperStatus_Type()
)
vasServerOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vasServerOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    vasServerOperStatus.setDescription("Indicates the operational status of the VAS sever.")
_MplsVpnAutoLearnGrp_ObjectIdentity = ObjectIdentity
mplsVpnAutoLearnGrp = _MplsVpnAutoLearnGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 17)
)
_MplsVpnSoftwareCountersTable_Object = MibTable
mplsVpnSoftwareCountersTable = _MplsVpnSoftwareCountersTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 17, 1)
)
if mibBuilder.loadTexts:
    mplsVpnSoftwareCountersTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnSoftwareCountersTable.setDescription("The MPLS VPN software counters table provides information on various system software counters related to MPLS VPN auto learn.")
_MplsVpnSoftwareCountersEntry_Object = MibTableRow
mplsVpnSoftwareCountersEntry = _MplsVpnSoftwareCountersEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 17, 1, 1)
)
mplsVpnSoftwareCountersEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
)
if mibBuilder.loadTexts:
    mplsVpnSoftwareCountersEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnSoftwareCountersEntry.setDescription("Entry containing information about MPLS VPN auto learn SW counters.")


class _MplsVpnMaxHWMappings_Type(Integer32):
    """Custom type mplsVpnMaxHWMappings based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_MplsVpnMaxHWMappings_Type.__name__ = "Integer32"
_MplsVpnMaxHWMappings_Object = MibTableColumn
mplsVpnMaxHWMappings = _MplsVpnMaxHWMappings_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 17, 1, 1, 1),
    _MplsVpnMaxHWMappings_Type()
)
mplsVpnMaxHWMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnMaxHWMappings.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnMaxHWMappings.setDescription("The maximum number of MPLS VPN mappings supported by HW (including all kinds of mappings).")


class _MplsVpnCurrentHWMappings_Type(Integer32):
    """Custom type mplsVpnCurrentHWMappings based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_MplsVpnCurrentHWMappings_Type.__name__ = "Integer32"
_MplsVpnCurrentHWMappings_Object = MibTableColumn
mplsVpnCurrentHWMappings = _MplsVpnCurrentHWMappings_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 1, 17, 1, 1, 2),
    _MplsVpnCurrentHWMappings_Type()
)
mplsVpnCurrentHWMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnCurrentHWMappings.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnCurrentHWMappings.setDescription("The current number of HW MPLS VPN mappings in use.")

# Managed Objects groups

pcubeSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 1)
)
pcubeSystemGroup.setObjects(
      *(("PCUBE-SE-MIB", "sysOperationalStatus"),
        ("PCUBE-SE-MIB", "sysFailureRecovery"),
        ("PCUBE-SE-MIB", "sysVersion"))
)
if mibBuilder.loadTexts:
    pcubeSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeSystemGroup.setDescription("System related inforamation.")

pcubeChassisGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 2)
)
pcubeChassisGroup.setObjects(
      *(("PCUBE-SE-MIB", "pchassisSysType"),
        ("PCUBE-SE-MIB", "pchassisPowerSupplyAlarm"),
        ("PCUBE-SE-MIB", "pchassisFansAlarm"),
        ("PCUBE-SE-MIB", "pchassisTempAlarm"),
        ("PCUBE-SE-MIB", "pchassisVoltageAlarm"),
        ("PCUBE-SE-MIB", "pchassisNumSlots"),
        ("PCUBE-SE-MIB", "pchassisSlotConfig"),
        ("PCUBE-SE-MIB", "pchassisPsuType"),
        ("PCUBE-SE-MIB", "pchassisLineFeedAlarm"))
)
if mibBuilder.loadTexts:
    pcubeChassisGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeChassisGroup.setDescription("Chassis related information.")

pcuebModuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 3)
)
pcuebModuleGroup.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pmoduleType"),
        ("PCUBE-SE-MIB", "pmoduleNumTrafficProcessors"),
        ("PCUBE-SE-MIB", "pmoduleSlotNum"),
        ("PCUBE-SE-MIB", "pmoduleHwVersion"),
        ("PCUBE-SE-MIB", "pmoduleNumPorts"),
        ("PCUBE-SE-MIB", "pmoduleNumLinks"),
        ("PCUBE-SE-MIB", "pmoduleConnectionMode"),
        ("PCUBE-SE-MIB", "pmoduleSerialNumber"),
        ("PCUBE-SE-MIB", "pmoduleUpStreamAttackFilteringTime"),
        ("PCUBE-SE-MIB", "pmoduleUpStreamLastAttackFilteringTime"),
        ("PCUBE-SE-MIB", "pmoduleDownStreamAttackFilteringTime"),
        ("PCUBE-SE-MIB", "pmoduleDownStreamLastAttackFilteringTime"),
        ("PCUBE-SE-MIB", "pmoduleAttackObjectsClearTime"),
        ("PCUBE-SE-MIB", "pmoduleAdminStatus"),
        ("PCUBE-SE-MIB", "pmoduleOperStatus"))
)
if mibBuilder.loadTexts:
    pcuebModuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcuebModuleGroup.setDescription("Module related information.")

pcubeLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 4)
)
pcubeLinkGroup.setObjects(
      *(("PCUBE-SE-MIB", "linkModuleIndex"),
        ("PCUBE-SE-MIB", "linkIndex"),
        ("PCUBE-SE-MIB", "linkAdminModeOnActive"),
        ("PCUBE-SE-MIB", "linkAdminModeOnFailure"),
        ("PCUBE-SE-MIB", "linkOperMode"),
        ("PCUBE-SE-MIB", "linkStatusReflectionEnable"),
        ("PCUBE-SE-MIB", "linkSubscriberSidePortIndex"),
        ("PCUBE-SE-MIB", "linkNetworkSidePortIndex"))
)
if mibBuilder.loadTexts:
    pcubeLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeLinkGroup.setDescription("Link related information.")

pcubeDiskGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 5)
)
pcubeDiskGroup.setObjects(
      *(("PCUBE-SE-MIB", "diskNumUsedBytes"),
        ("PCUBE-SE-MIB", "diskNumFreeBytes"))
)
if mibBuilder.loadTexts:
    pcubeDiskGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeDiskGroup.setDescription("Disk related information.")

pcubeRdrFormatterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 6)
)
pcubeRdrFormatterGroup.setObjects(
      *(("PCUBE-SE-MIB", "rdrFormatterEnable"),
        ("PCUBE-SE-MIB", "rdrFormatterDestIPAddr"),
        ("PCUBE-SE-MIB", "rdrFormatterDestPort"),
        ("PCUBE-SE-MIB", "rdrFormatterDestPriority"),
        ("PCUBE-SE-MIB", "rdrFormatterDestStatus"),
        ("PCUBE-SE-MIB", "rdrFormatterDestConnectionStatus"),
        ("PCUBE-SE-MIB", "rdrFormatterDestNumReportsSent"),
        ("PCUBE-SE-MIB", "rdrFormatterDestNumReportsDiscarded"),
        ("PCUBE-SE-MIB", "rdrFormatterDestReportRate"),
        ("PCUBE-SE-MIB", "rdrFormatterDestReportRatePeak"),
        ("PCUBE-SE-MIB", "rdrFormatterDestReportRatePeakTime"),
        ("PCUBE-SE-MIB", "rdrFormatterNumReportsSent"),
        ("PCUBE-SE-MIB", "rdrFormatterNumReportsDiscarded"),
        ("PCUBE-SE-MIB", "rdrFormatterClearCountersTime"),
        ("PCUBE-SE-MIB", "rdrFormatterReportRate"),
        ("PCUBE-SE-MIB", "rdrFormatterReportRatePeak"),
        ("PCUBE-SE-MIB", "rdrFormatterReportRatePeakTime"),
        ("PCUBE-SE-MIB", "rdrFormatterProtocol"),
        ("PCUBE-SE-MIB", "rdrFormatterForwardingMode"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryDestPriority"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryDestStatus"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryIndex"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryName"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryNumReportsSent"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryNumReportsDiscarded"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryReportRate"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryReportRatePeak"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryReportRatePeakTime"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryNumReportsQueued"))
)
if mibBuilder.loadTexts:
    pcubeRdrFormatterGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeRdrFormatterGroup.setDescription("RDR-Formatter related information.")

pcubeLoggerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 7)
)
pcubeLoggerGroup.setObjects(
      *(("PCUBE-SE-MIB", "loggerUserLogEnable"),
        ("PCUBE-SE-MIB", "loggerUserLogNumInfo"),
        ("PCUBE-SE-MIB", "loggerUserLogNumWarning"),
        ("PCUBE-SE-MIB", "loggerUserLogNumError"),
        ("PCUBE-SE-MIB", "loggerUserLogNumFatal"),
        ("PCUBE-SE-MIB", "loggerUserLogClearCountersTime"))
)
if mibBuilder.loadTexts:
    pcubeLoggerGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeLoggerGroup.setDescription("Logger related information.")

pcubeSubscribersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 8)
)
pcubeSubscribersGroup.setObjects(
      *(("PCUBE-SE-MIB", "subscribersNumIntroduced"),
        ("PCUBE-SE-MIB", "subscribersNumFree"),
        ("PCUBE-SE-MIB", "subscribersNumIpAddrMappings"),
        ("PCUBE-SE-MIB", "subscribersNumIpAddrMappingsFree"),
        ("PCUBE-SE-MIB", "subscribersNumIpRangeMappings"),
        ("PCUBE-SE-MIB", "subscribersNumIpRangeMappingsFree"),
        ("PCUBE-SE-MIB", "subscribersNumVlanMappings"),
        ("PCUBE-SE-MIB", "subscribersNumVlanMappingsFree"),
        ("PCUBE-SE-MIB", "subscribersNumActive"),
        ("PCUBE-SE-MIB", "subscribersNumActivePeak"),
        ("PCUBE-SE-MIB", "subscribersNumActivePeakTime"),
        ("PCUBE-SE-MIB", "subscribersNumUpdates"),
        ("PCUBE-SE-MIB", "subscribersCountersClearTime"),
        ("PCUBE-SE-MIB", "subscribersNumTpIpRanges"),
        ("PCUBE-SE-MIB", "subscribersNumTpIpRangesFree"),
        ("PCUBE-SE-MIB", "subscribersNumAnonymous"),
        ("PCUBE-SE-MIB", "subscribersNumWithSessions"),
        ("PCUBE-SE-MIB", "spIndex"),
        ("PCUBE-SE-MIB", "spName"),
        ("PCUBE-SE-MIB", "spType"),
        ("PCUBE-SE-MIB", "spvSubName"),
        ("PCUBE-SE-MIB", "spvPropertyName"),
        ("PCUBE-SE-MIB", "spvRowStatus"),
        ("PCUBE-SE-MIB", "spvPropertyStringValue"),
        ("PCUBE-SE-MIB", "spvPropertyUintValue"),
        ("PCUBE-SE-MIB", "spvPropertyCounter64Value"))
)
if mibBuilder.loadTexts:
    pcubeSubscribersGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeSubscribersGroup.setDescription("Subscriber related information.")

pcubeTrafficProcessorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 9)
)
pcubeTrafficProcessorGroup.setObjects(
      *(("PCUBE-SE-MIB", "tpModuleIndex"),
        ("PCUBE-SE-MIB", "tpIndex"),
        ("PCUBE-SE-MIB", "tpTotalNumHandledPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumHandledFlows"),
        ("PCUBE-SE-MIB", "tpNumActiveFlows"),
        ("PCUBE-SE-MIB", "tpNumActiveFlowsPeak"),
        ("PCUBE-SE-MIB", "tpNumActiveFlowsPeakTime"),
        ("PCUBE-SE-MIB", "tpNumTcpActiveFlows"),
        ("PCUBE-SE-MIB", "tpNumTcpActiveFlowsPeak"),
        ("PCUBE-SE-MIB", "tpNumTcpActiveFlowsPeakTime"),
        ("PCUBE-SE-MIB", "tpNumUdpActiveFlows"),
        ("PCUBE-SE-MIB", "tpNumUdpActiveFlowsPeak"),
        ("PCUBE-SE-MIB", "tpNumUdpActiveFlowsPeakTime"),
        ("PCUBE-SE-MIB", "tpNumNonTcpUdpActiveFlows"),
        ("PCUBE-SE-MIB", "tpNumNonTcpUdpActiveFlowsPeak"),
        ("PCUBE-SE-MIB", "tpNumNonTcpUdpActiveFlowsPeakTime"),
        ("PCUBE-SE-MIB", "tpTotalNumBlockedPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumBlockedFlows"),
        ("PCUBE-SE-MIB", "tpTotalNumDiscardedPacketsDueToBwLimit"),
        ("PCUBE-SE-MIB", "tpTotalNumWredDiscardedPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumFragments"),
        ("PCUBE-SE-MIB", "tpTotalNumNonIpPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumIpCrcErrPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumIpLengthErrPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumIpBroadcastPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumTtlErrPackets"),
        ("PCUBE-SE-MIB", "tpTotalNumTcpUdpCrcErrPackets"),
        ("PCUBE-SE-MIB", "tpClearCountersTime"),
        ("PCUBE-SE-MIB", "tpHandledPacketsRate"),
        ("PCUBE-SE-MIB", "tpHandledPacketsRatePeak"),
        ("PCUBE-SE-MIB", "tpHandledPacketsRatePeakTime"),
        ("PCUBE-SE-MIB", "tpHandledFlowsRate"),
        ("PCUBE-SE-MIB", "tpHandledFlowsRatePeak"),
        ("PCUBE-SE-MIB", "tpHandledFlowsRatePeakTime"),
        ("PCUBE-SE-MIB", "tpCpuUtilization"),
        ("PCUBE-SE-MIB", "tpCpuUtilizationPeak"),
        ("PCUBE-SE-MIB", "tpCpuUtilizationPeakTime"),
        ("PCUBE-SE-MIB", "tpFlowsCapacityUtilization"),
        ("PCUBE-SE-MIB", "tpFlowsCapacityUtilizationPeak"),
        ("PCUBE-SE-MIB", "tpFlowsCapacityUtilizationPeakTime"),
        ("PCUBE-SE-MIB", "tpServiceLoss"))
)
if mibBuilder.loadTexts:
    pcubeTrafficProcessorGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeTrafficProcessorGroup.setDescription("Traffic processors related information.")

pcubePortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 10)
)
pcubePortGroup.setObjects(
      *(("PCUBE-SE-MIB", "pportModuleIndex"),
        ("PCUBE-SE-MIB", "pportIndex"),
        ("PCUBE-SE-MIB", "pportType"),
        ("PCUBE-SE-MIB", "pportNumTxQueues"),
        ("PCUBE-SE-MIB", "pportIfIndex"),
        ("PCUBE-SE-MIB", "pportAdminSpeed"),
        ("PCUBE-SE-MIB", "pportAdminDuplex"),
        ("PCUBE-SE-MIB", "pportOperDuplex"),
        ("PCUBE-SE-MIB", "pportLinkIndex"),
        ("PCUBE-SE-MIB", "pportOperStatus"))
)
if mibBuilder.loadTexts:
    pcubePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubePortGroup.setDescription("Ports related information.")

pcubeTxQueuesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 11)
)
pcubeTxQueuesGroup.setObjects(
      *(("PCUBE-SE-MIB", "txQueuesModuleIndex"),
        ("PCUBE-SE-MIB", "txQueuesPortIndex"),
        ("PCUBE-SE-MIB", "txQueuesQueueIndex"),
        ("PCUBE-SE-MIB", "txQueuesDescription"),
        ("PCUBE-SE-MIB", "txQueuesBandwidth"),
        ("PCUBE-SE-MIB", "txQueuesUtilization"),
        ("PCUBE-SE-MIB", "txQueuesUtilizationPeak"),
        ("PCUBE-SE-MIB", "txQueuesUtilizationPeakTime"),
        ("PCUBE-SE-MIB", "txQueuesClearCountersTime"),
        ("PCUBE-SE-MIB", "txQueuesDroppedBytes"))
)
if mibBuilder.loadTexts:
    pcubeTxQueuesGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeTxQueuesGroup.setDescription("Tx queue related information")

pcubeGlobalControllersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 12)
)
pcubeGlobalControllersGroup.setObjects(
      *(("PCUBE-SE-MIB", "globalControllersModuleIndex"),
        ("PCUBE-SE-MIB", "globalControllersPortIndex"),
        ("PCUBE-SE-MIB", "globalControllersIndex"),
        ("PCUBE-SE-MIB", "globalControllersDescription"),
        ("PCUBE-SE-MIB", "globalControllersBandwidth"),
        ("PCUBE-SE-MIB", "globalControllersUtilization"),
        ("PCUBE-SE-MIB", "globalControllersUtilizationPeak"),
        ("PCUBE-SE-MIB", "globalControllersUtilizationPeakTime"),
        ("PCUBE-SE-MIB", "globalControllersClearCountersTime"),
        ("PCUBE-SE-MIB", "globalControllersDroppedBytes"))
)
if mibBuilder.loadTexts:
    pcubeGlobalControllersGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeGlobalControllersGroup.setDescription("Global controllers related information.")

pcubeApplicationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 13)
)
pcubeApplicationGroup.setObjects(
      *(("PCUBE-SE-MIB", "appName"),
        ("PCUBE-SE-MIB", "appDescription"),
        ("PCUBE-SE-MIB", "appVersion"),
        ("PCUBE-SE-MIB", "apIndex"),
        ("PCUBE-SE-MIB", "apName"),
        ("PCUBE-SE-MIB", "apType"),
        ("PCUBE-SE-MIB", "apvPropertyName"),
        ("PCUBE-SE-MIB", "apvRowStatus"),
        ("PCUBE-SE-MIB", "apvPropertyStringValue"),
        ("PCUBE-SE-MIB", "apvPropertyUintValue"),
        ("PCUBE-SE-MIB", "apvPropertyCounter64Value"))
)
if mibBuilder.loadTexts:
    pcubeApplicationGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeApplicationGroup.setDescription("Application related information.")

pcubeTrafficCountersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 14)
)
pcubeTrafficCountersGroup.setObjects(
      *(("PCUBE-SE-MIB", "trafficCounterIndex"),
        ("PCUBE-SE-MIB", "trafficCounterValue"),
        ("PCUBE-SE-MIB", "trafficCounterName"),
        ("PCUBE-SE-MIB", "trafficCounterType"))
)
if mibBuilder.loadTexts:
    pcubeTrafficCountersGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeTrafficCountersGroup.setDescription("Traffic counter related information.")

pcubeAttackGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 15)
)
pcubeAttackGroup.setObjects(
      *(("PCUBE-SE-MIB", "attackTypeIndex"),
        ("PCUBE-SE-MIB", "attackTypeName"),
        ("PCUBE-SE-MIB", "attackTypeCurrentNumAttacks"),
        ("PCUBE-SE-MIB", "attackTypeTotalNumAttacks"),
        ("PCUBE-SE-MIB", "attackTypeTotalNumFlows"),
        ("PCUBE-SE-MIB", "attackTypeTotalNumSeconds"))
)
if mibBuilder.loadTexts:
    pcubeAttackGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeAttackGroup.setDescription("Attacks related information.")

pcubeVasTrafficForwardingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 16)
)
pcubeVasTrafficForwardingGroup.setObjects(
      *(("PCUBE-SE-MIB", "vasServerIndex"),
        ("PCUBE-SE-MIB", "vasServerId"),
        ("PCUBE-SE-MIB", "vasServerAdminStatus"),
        ("PCUBE-SE-MIB", "vasServerOperStatus"))
)
if mibBuilder.loadTexts:
    pcubeVasTrafficForwardingGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeVasTrafficForwardingGroup.setDescription("VAS traffic forwarding related information.")

pcubeMplsVpnAutoLearnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 17)
)
pcubeMplsVpnAutoLearnGroup.setObjects(
      *(("PCUBE-SE-MIB", "mplsVpnMaxHWMappings"),
        ("PCUBE-SE-MIB", "mplsVpnCurrentHWMappings"))
)
if mibBuilder.loadTexts:
    pcubeMplsVpnAutoLearnGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeMplsVpnAutoLearnGroup.setDescription("MPLS VPN auto learning related information.")

pcubeTrapObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 1, 18)
)
pcubeTrapObjectsGroup.setObjects(
      *(("PCUBE-SE-MIB", "pcubeSeEventGenericString1"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString2"),
        ("PCUBE-SE-MIB", "pullRequestNumber"))
)
if mibBuilder.loadTexts:
    pcubeTrapObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeTrapObjectsGroup.setDescription("Notifications' objects group.")


# Notification objects

operationalStatusOperationalTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 1)
)
operationalStatusOperationalTrap.setObjects(
    ("PCUBE-SE-MIB", "sysOperationalStatus")
)
if mibBuilder.loadTexts:
    operationalStatusOperationalTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    operationalStatusOperationalTrap.setDescription("OperationalStatusOperational notification signifies that the agent entity has detected the sysOperationalStatus object in this MIB has changed to 'operational(3)'.")

operationalStatusWarningTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 2)
)
operationalStatusWarningTrap.setObjects(
    ("PCUBE-SE-MIB", "sysOperationalStatus")
)
if mibBuilder.loadTexts:
    operationalStatusWarningTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    operationalStatusWarningTrap.setDescription("OperationalStatusWarning notification signifies that the agent entity has detected the sysOperationalStatus object in this MIB has changed to 'warning(4)'.")

operationalStatusFailureTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 3)
)
operationalStatusFailureTrap.setObjects(
    ("PCUBE-SE-MIB", "sysOperationalStatus")
)
if mibBuilder.loadTexts:
    operationalStatusFailureTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    operationalStatusFailureTrap.setDescription("OperationalStatusFailure notification signifies that the agent entity has detected the sysOperationalStatus object in this MIB has changed to 'failure(5)'.")

systemResetTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 4)
)
if mibBuilder.loadTexts:
    systemResetTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    systemResetTrap.setDescription("A systemReset notification signifies that the agent entity is about to reset itself either per user's request or due to a fatal event.")

chassisTempAlarmOnTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 5)
)
chassisTempAlarmOnTrap.setObjects(
    ("PCUBE-SE-MIB", "pchassisTempAlarm")
)
if mibBuilder.loadTexts:
    chassisTempAlarmOnTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chassisTempAlarmOnTrap.setDescription("A chassisTempAlarmOn notification signifies that the agent entity has detected the chassisTempAlarm object in this MIB has changed to the 'on(3)' state (temperature is too high).")

chassisTempAlarmOffTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 6)
)
chassisTempAlarmOffTrap.setObjects(
    ("PCUBE-SE-MIB", "pchassisTempAlarm")
)
if mibBuilder.loadTexts:
    chassisTempAlarmOffTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chassisTempAlarmOffTrap.setDescription("A chassisTempAlarmOff notification signifies that the agent entity has detected the chassisTempAlarm object in this MIB has changed to the 'off(2)' state (temperature level is back to normal).")

chassisVoltageAlarmOnTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 7)
)
chassisVoltageAlarmOnTrap.setObjects(
    ("PCUBE-SE-MIB", "pchassisVoltageAlarm")
)
if mibBuilder.loadTexts:
    chassisVoltageAlarmOnTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chassisVoltageAlarmOnTrap.setDescription("A chassisVoltageAlarmOn notification signifies that the agent entity has detected the chassisVoltageAlarm object in this MIB has changed to the 'on(3)' state (voltage level is too high).")

chassisFansAlarmOnTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 8)
)
chassisFansAlarmOnTrap.setObjects(
    ("PCUBE-SE-MIB", "pchassisFansAlarm")
)
if mibBuilder.loadTexts:
    chassisFansAlarmOnTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chassisFansAlarmOnTrap.setDescription("A chassisFanStatusFailure notification signifies that the agent entity has detected the chassisFansAlarm object in this MIB has changed to the 'on(3)' state.")

chassisPowerSupplyAlarmOnTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 9)
)
chassisPowerSupplyAlarmOnTrap.setObjects(
    ("PCUBE-SE-MIB", "pchassisPowerSupplyAlarm")
)
if mibBuilder.loadTexts:
    chassisPowerSupplyAlarmOnTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chassisPowerSupplyAlarmOnTrap.setDescription("A chassisPsuStatusFailure notification signifies that the agent entity has detected the chassisPowerSupplyAlarm object in this MIB has changed to the 'on(3)' state.")

rdrActiveConnectionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 10)
)
rdrActiveConnectionTrap.setObjects(
      *(("PCUBE-SE-MIB", "rdrFormatterDestIPAddr"),
        ("PCUBE-SE-MIB", "rdrFormatterDestStatus"))
)
if mibBuilder.loadTexts:
    rdrActiveConnectionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rdrActiveConnectionTrap.setDescription("RdrConnectionDestTypeActive notification signifies that the agent entity has detected the rdrFormatterDestStatus object in this MIB has changed to the 'active(2)' state.")

rdrNoActiveConnectionTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 11)
)
if mibBuilder.loadTexts:
    rdrNoActiveConnectionTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rdrNoActiveConnectionTrap.setDescription("A rdrNoActiveConnection notification signifies that the agent entity has detected there is no active connection between the RDR-formatter and any Data Collector.")

rdrConnectionUpTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 12)
)
rdrConnectionUpTrap.setObjects(
      *(("PCUBE-SE-MIB", "rdrFormatterDestIPAddr"),
        ("PCUBE-SE-MIB", "rdrFormatterDestConnectionStatus"))
)
if mibBuilder.loadTexts:
    rdrConnectionUpTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rdrConnectionUpTrap.setDescription("RdrConnectionStatusUp notification signifies that the agent entity has detected the rdrFormatterDestConnectionStatus object in this MIB has changed to 'up(2)'.")

rdrConnectionDownTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 13)
)
rdrConnectionDownTrap.setObjects(
      *(("PCUBE-SE-MIB", "rdrFormatterDestIPAddr"),
        ("PCUBE-SE-MIB", "rdrFormatterDestConnectionStatus"))
)
if mibBuilder.loadTexts:
    rdrConnectionDownTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rdrConnectionDownTrap.setDescription("RdrConnectionStatusDown notification signifies that the agent entity has detected the rdrFormatterDestConnectionStatus object in this MIB has changed to 'down(3)'.")

telnetSessionStartedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 14)
)
if mibBuilder.loadTexts:
    telnetSessionStartedTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    telnetSessionStartedTrap.setDescription("Replaced by the more generic sessionStartedTrap.")

telnetSessionEndedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 15)
)
if mibBuilder.loadTexts:
    telnetSessionEndedTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    telnetSessionEndedTrap.setDescription("Replaced by the more generic sessionEndedTrap.")

telnetSessionDeniedAccessTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 16)
)
if mibBuilder.loadTexts:
    telnetSessionDeniedAccessTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    telnetSessionDeniedAccessTrap.setDescription("Replaced by the more generic sessionDeniedAccessTrap.")

telnetSessionBadLoginTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 17)
)
if mibBuilder.loadTexts:
    telnetSessionBadLoginTrap.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    telnetSessionBadLoginTrap.setDescription("Replaced by the more generic sessionBadLoginTrap.")

loggerUserLogIsFullTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 18)
)
if mibBuilder.loadTexts:
    loggerUserLogIsFullTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    loggerUserLogIsFullTrap.setDescription("A loggerUserLogIsFull notification signifies that the agent entity has detected the User log file is full. In such case the agent entity rolls to the next file.")

sntpClockDriftWarnTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 19)
)
if mibBuilder.loadTexts:
    sntpClockDriftWarnTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sntpClockDriftWarnTrap.setDescription("An sntpClockDriftWarn notification signifies that the entity's SNTP agent did not receive time update for a long period, this may cause a time drift.")

linkModeBypassTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 20)
)
linkModeBypassTrap.setObjects(
    ("PCUBE-SE-MIB", "linkOperMode")
)
if mibBuilder.loadTexts:
    linkModeBypassTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    linkModeBypassTrap.setDescription("A linkModeBypass notification signifies that the agent entity has detected that the linkOperMode object in this MIB has changed to 'bypass(2)'.")

linkModeForwardingTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 21)
)
linkModeForwardingTrap.setObjects(
    ("PCUBE-SE-MIB", "linkOperMode")
)
if mibBuilder.loadTexts:
    linkModeForwardingTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    linkModeForwardingTrap.setDescription("A linkModeForwarding notification signifies that the agent entity has detected that the linkOperMode object in this MIB has changed to 'forwarding(3)'.")

linkModeCutoffTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 22)
)
linkModeCutoffTrap.setObjects(
    ("PCUBE-SE-MIB", "linkOperMode")
)
if mibBuilder.loadTexts:
    linkModeCutoffTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    linkModeCutoffTrap.setDescription("A linkModeCutoff notification signifies that the agent entity has detected that the linkOperMode object in this MIB has changed to 'cutoff(4)'.")

moduleAttackFilterActivatedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 25)
)
moduleAttackFilterActivatedTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString1"))
)
if mibBuilder.loadTexts:
    moduleAttackFilterActivatedTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleAttackFilterActivatedTrap.setDescription("A moduleAttackFilterActivated notification signifies that the agent entity's attack filter module has activated a filter. The pcubeSeEventGenericString1 is the type of attack-filter, which was activated.")

moduleAttackFilterDeactivatedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 26)
)
moduleAttackFilterDeactivatedTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString1"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString2"))
)
if mibBuilder.loadTexts:
    moduleAttackFilterDeactivatedTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleAttackFilterDeactivatedTrap.setDescription("A portAttackFilterDeactivated notification signifies that the agent entity's attack filter module has removed a filter that was previously activated. The pcubeSeEventGenericString1 is the attack-filter type, which was sent in the corresponding moduleAttackFilterActivatedTrap. the pcubeSeEventGenericString2 is the reason for deactivating the filter.")

moduleEmAgentGenericTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 27)
)
moduleEmAgentGenericTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString1"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString2"))
)
if mibBuilder.loadTexts:
    moduleEmAgentGenericTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleEmAgentGenericTrap.setDescription("A generic notification used by the P-Cube EM agent. pcubeSeEventGenericString1 specifies what notification is it, and pcubeSeEventGenericString2 is the relevant parameter.")

linkModeSniffingTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 28)
)
linkModeSniffingTrap.setObjects(
    ("PCUBE-SE-MIB", "linkOperMode")
)
if mibBuilder.loadTexts:
    linkModeSniffingTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    linkModeSniffingTrap.setDescription("A linkModeSniffing notification signifies that the agent entity has detected that the linkOperMode object in this MIB has changed to 'sniffing(5)'.")

moduleRedundancyReadyTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 29)
)
moduleRedundancyReadyTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pmoduleOperStatus"))
)
if mibBuilder.loadTexts:
    moduleRedundancyReadyTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleRedundancyReadyTrap.setDescription("A moduleRedundancyReady notification signifies that the module was able to connect and synchronize with a redundant entity, and is now ready to handle fail-over if needed.")

moduleRedundantConfigurationMismatchTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 30)
)
moduleRedundantConfigurationMismatchTrap.setObjects(
    ("PCUBE-SE-MIB", "pmoduleIndex")
)
if mibBuilder.loadTexts:
    moduleRedundantConfigurationMismatchTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleRedundantConfigurationMismatchTrap.setDescription("A moduleRedundantConfigurationMismatch notification signifies that the module was not able to synchronize with a redundant entity, due to a essential configuration parameters that are do not match between the module and the redundant entity.")

moduleLostRedundancyTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 31)
)
moduleLostRedundancyTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pmoduleOperStatus"))
)
if mibBuilder.loadTexts:
    moduleLostRedundancyTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleLostRedundancyTrap.setDescription("A moduleLostRedundancy notification signifies that the module has lost the ability to perform the fail-over procedure.")

moduleSmConnectionDownTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 32)
)
moduleSmConnectionDownTrap.setObjects(
    ("PCUBE-SE-MIB", "pmoduleIndex")
)
if mibBuilder.loadTexts:
    moduleSmConnectionDownTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleSmConnectionDownTrap.setDescription("A moduleSmConnectionDown notification signifies that the module's virtual connection to the subscriber manager is broken.")

moduleSmConnectionUpTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 33)
)
moduleSmConnectionUpTrap.setObjects(
    ("PCUBE-SE-MIB", "pmoduleIndex")
)
if mibBuilder.loadTexts:
    moduleSmConnectionUpTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleSmConnectionUpTrap.setDescription("A moduleSmConnectionUp notification signifies that the module's virtual connection to the subscriber manager is up and working.")

moduleOperStatusChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 34)
)
moduleOperStatusChangeTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pmoduleOperStatus"))
)
if mibBuilder.loadTexts:
    moduleOperStatusChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    moduleOperStatusChangeTrap.setDescription("A moduleOperStatusChangeTrap notification signifies that the moduleOperStatus has changed its value.")

portOperStatusChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 35)
)
portOperStatusChangeTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pportIndex"),
        ("PCUBE-SE-MIB", "pportOperStatus"))
)
if mibBuilder.loadTexts:
    portOperStatusChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    portOperStatusChangeTrap.setDescription("A portOperStatusChangeTrap notification signifies that the portOperStatus object of the portIndex has changed its value, i.e., the link was forced down or the force down was released.")

chassisLineFeedAlarmOnTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 36)
)
chassisLineFeedAlarmOnTrap.setObjects(
    ("PCUBE-SE-MIB", "pchassisLineFeedAlarm")
)
if mibBuilder.loadTexts:
    chassisLineFeedAlarmOnTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chassisLineFeedAlarmOnTrap.setDescription("A chassisLineFeedAlarmOn notification signifies that the agent entity has detected the chassisLineFeed object in this MIB has changed to the 'on(3)' state.")

rdrFormatterCategoryDiscardingReportsTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 37)
)
rdrFormatterCategoryDiscardingReportsTrap.setObjects(
    ("PCUBE-SE-MIB", "rdrFormatterCategoryIndex")
)
if mibBuilder.loadTexts:
    rdrFormatterCategoryDiscardingReportsTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rdrFormatterCategoryDiscardingReportsTrap.setDescription("rdrCategoryDiscardingReportsTrap notification signifies that the agent entity has detected that reports send to this category are being discarded. The rdrFormatterCategoryNumReportsDiscarded object in this MIB is counting the amount of discarded reports.")

rdrFormatterCategoryStoppedDiscardingReportsTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 38)
)
rdrFormatterCategoryStoppedDiscardingReportsTrap.setObjects(
    ("PCUBE-SE-MIB", "rdrFormatterCategoryIndex")
)
if mibBuilder.loadTexts:
    rdrFormatterCategoryStoppedDiscardingReportsTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rdrFormatterCategoryStoppedDiscardingReportsTrap.setDescription("rdrCategoryStoppedDiscardingReportsTrap notification signifies that the agent entity has detected that reports send to this category are not being discarded any more. The rdrFormatterCategoryNumReportsDiscarded object in this MIB is counting the amount of discarded reports.")

sessionStartedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 39)
)
sessionStartedTrap.setObjects(
    ("PCUBE-SE-MIB", "pcubeSeEventGenericString1")
)
if mibBuilder.loadTexts:
    sessionStartedTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sessionStartedTrap.setDescription("A sessionStarted notification signifies that the agent entity has accepted a new session. The pcubeSeEventGenericString1 is the session type (telnet/SSH) and client IP address.")

sessionEndedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 40)
)
sessionEndedTrap.setObjects(
    ("PCUBE-SE-MIB", "pcubeSeEventGenericString1")
)
if mibBuilder.loadTexts:
    sessionEndedTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sessionEndedTrap.setDescription("A sessionEnded notification signifies that the agent entity has detected end of a session. The pcubeSeEventGenericString1 is the session type (telnet/SSH) and client IP address.")

sessionDeniedAccessTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 41)
)
if mibBuilder.loadTexts:
    sessionDeniedAccessTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sessionDeniedAccessTrap.setDescription("A sessionDeniedAccess notification signifies that the agent entity has refused a session from unauthorized source. The pcubeSeEventGenericString1 is the session type (telnet/SSH) and client IP address.")

sessionBadLoginTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 42)
)
if mibBuilder.loadTexts:
    sessionBadLoginTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sessionBadLoginTrap.setDescription("A sessionBadLogin notification signifies that the agent entity has detected attempt to login with a wrong password. The pcubeSeEventGenericString1 is the session type (telnet/SSH) and client IP address.")

illegalSubscriberMappingTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 43)
)
illegalSubscriberMappingTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "pcubeSeEventGenericString1"))
)
if mibBuilder.loadTexts:
    illegalSubscriberMappingTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    illegalSubscriberMappingTrap.setDescription("A illegalSubscriberMappingTrap notification signifies that some external entity has attempted to create illegal or inconsistent subscriber mappings. The pcubeSeEventGenericString1 contains a message describing the problem.")

loggerLineAttackLogFullTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 44)
)
if mibBuilder.loadTexts:
    loggerLineAttackLogFullTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    loggerLineAttackLogFullTrap.setDescription("Signifies that the agent entity has detected the line-attack log file is full. In such case the agent entity rolls to the next file.")

vasServerOpertionalStatusChangeTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 45)
)
vasServerOpertionalStatusChangeTrap.setObjects(
      *(("PCUBE-SE-MIB", "pmoduleIndex"),
        ("PCUBE-SE-MIB", "vasServerIndex"),
        ("PCUBE-SE-MIB", "vasServerId"),
        ("PCUBE-SE-MIB", "vasServerOperStatus"))
)
if mibBuilder.loadTexts:
    vasServerOpertionalStatusChangeTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vasServerOpertionalStatusChangeTrap.setDescription("Signifies that the agent entity has detected that the vas server operational status has changed.")

pullRequestRetryFailedTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 47)
)
pullRequestRetryFailedTrap.setObjects(
      *(("PCUBE-SE-MIB", "pcubeSeEventGenericString1"),
        ("PCUBE-SE-MIB", "pullRequestNumber"))
)
if mibBuilder.loadTexts:
    pullRequestRetryFailedTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pullRequestRetryFailedTrap.setDescription("Signifies that an unknown subscriber wasn't identified after a certain number of pull requests. The value of pcubeSeEventGenericString1 is the subscriber id and the pullRequestNumber is the number of pull requests made on this sub.")

mplsVpnTotalHWMappingsThresholdExceededTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 5655, 4, 0, 48)
)
mplsVpnTotalHWMappingsThresholdExceededTrap.setObjects(
    ("PCUBE-SE-MIB", "mplsVpnCurrentHWMappings")
)
if mibBuilder.loadTexts:
    mplsVpnTotalHWMappingsThresholdExceededTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsVpnTotalHWMappingsThresholdExceededTrap.setDescription("Sent when the value of mplsVpnCurrentHWMappings exceeds the allowed threshold.")


# Notifications groups

pcubeSeEventsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 3)
)
pcubeSeEventsGroup.setObjects(
      *(("PCUBE-SE-MIB", "operationalStatusOperationalTrap"),
        ("PCUBE-SE-MIB", "operationalStatusWarningTrap"),
        ("PCUBE-SE-MIB", "operationalStatusFailureTrap"),
        ("PCUBE-SE-MIB", "systemResetTrap"),
        ("PCUBE-SE-MIB", "chassisTempAlarmOnTrap"),
        ("PCUBE-SE-MIB", "chassisTempAlarmOffTrap"),
        ("PCUBE-SE-MIB", "chassisVoltageAlarmOnTrap"),
        ("PCUBE-SE-MIB", "chassisFansAlarmOnTrap"),
        ("PCUBE-SE-MIB", "chassisPowerSupplyAlarmOnTrap"),
        ("PCUBE-SE-MIB", "rdrActiveConnectionTrap"),
        ("PCUBE-SE-MIB", "rdrNoActiveConnectionTrap"),
        ("PCUBE-SE-MIB", "rdrConnectionUpTrap"),
        ("PCUBE-SE-MIB", "rdrConnectionDownTrap"),
        ("PCUBE-SE-MIB", "telnetSessionStartedTrap"),
        ("PCUBE-SE-MIB", "telnetSessionEndedTrap"),
        ("PCUBE-SE-MIB", "telnetSessionDeniedAccessTrap"),
        ("PCUBE-SE-MIB", "telnetSessionBadLoginTrap"),
        ("PCUBE-SE-MIB", "loggerUserLogIsFullTrap"),
        ("PCUBE-SE-MIB", "sntpClockDriftWarnTrap"),
        ("PCUBE-SE-MIB", "linkModeBypassTrap"),
        ("PCUBE-SE-MIB", "linkModeForwardingTrap"),
        ("PCUBE-SE-MIB", "linkModeCutoffTrap"),
        ("PCUBE-SE-MIB", "moduleAttackFilterActivatedTrap"),
        ("PCUBE-SE-MIB", "moduleAttackFilterDeactivatedTrap"),
        ("PCUBE-SE-MIB", "moduleEmAgentGenericTrap"),
        ("PCUBE-SE-MIB", "linkModeSniffingTrap"),
        ("PCUBE-SE-MIB", "moduleRedundancyReadyTrap"),
        ("PCUBE-SE-MIB", "moduleRedundantConfigurationMismatchTrap"),
        ("PCUBE-SE-MIB", "moduleLostRedundancyTrap"),
        ("PCUBE-SE-MIB", "moduleSmConnectionDownTrap"),
        ("PCUBE-SE-MIB", "moduleSmConnectionUpTrap"),
        ("PCUBE-SE-MIB", "moduleOperStatusChangeTrap"),
        ("PCUBE-SE-MIB", "portOperStatusChangeTrap"),
        ("PCUBE-SE-MIB", "chassisLineFeedAlarmOnTrap"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryDiscardingReportsTrap"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryStoppedDiscardingReportsTrap"),
        ("PCUBE-SE-MIB", "sessionStartedTrap"),
        ("PCUBE-SE-MIB", "sessionEndedTrap"),
        ("PCUBE-SE-MIB", "sessionDeniedAccessTrap"),
        ("PCUBE-SE-MIB", "sessionBadLoginTrap"),
        ("PCUBE-SE-MIB", "illegalSubscriberMappingTrap"),
        ("PCUBE-SE-MIB", "loggerLineAttackLogFullTrap"),
        ("PCUBE-SE-MIB", "vasServerOpertionalStatusChangeTrap"),
        ("PCUBE-SE-MIB", "pullRequestRetryFailedTrap"),
        ("PCUBE-SE-MIB", "mplsVpnTotalHWMappingsThresholdExceededTrap"))
)
if mibBuilder.loadTexts:
    pcubeSeEventsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    pcubeSeEventsGroup.setDescription("Pcube notifications. Contains deprecated objects.")

pcubeSeEventsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 4)
)
pcubeSeEventsGroupRev1.setObjects(
      *(("PCUBE-SE-MIB", "operationalStatusOperationalTrap"),
        ("PCUBE-SE-MIB", "operationalStatusWarningTrap"),
        ("PCUBE-SE-MIB", "operationalStatusFailureTrap"),
        ("PCUBE-SE-MIB", "systemResetTrap"),
        ("PCUBE-SE-MIB", "chassisTempAlarmOnTrap"),
        ("PCUBE-SE-MIB", "chassisTempAlarmOffTrap"),
        ("PCUBE-SE-MIB", "chassisVoltageAlarmOnTrap"),
        ("PCUBE-SE-MIB", "chassisFansAlarmOnTrap"),
        ("PCUBE-SE-MIB", "chassisPowerSupplyAlarmOnTrap"),
        ("PCUBE-SE-MIB", "rdrActiveConnectionTrap"),
        ("PCUBE-SE-MIB", "rdrNoActiveConnectionTrap"),
        ("PCUBE-SE-MIB", "rdrConnectionUpTrap"),
        ("PCUBE-SE-MIB", "rdrConnectionDownTrap"),
        ("PCUBE-SE-MIB", "loggerUserLogIsFullTrap"),
        ("PCUBE-SE-MIB", "sntpClockDriftWarnTrap"),
        ("PCUBE-SE-MIB", "linkModeBypassTrap"),
        ("PCUBE-SE-MIB", "linkModeForwardingTrap"),
        ("PCUBE-SE-MIB", "linkModeCutoffTrap"),
        ("PCUBE-SE-MIB", "moduleAttackFilterActivatedTrap"),
        ("PCUBE-SE-MIB", "moduleAttackFilterDeactivatedTrap"),
        ("PCUBE-SE-MIB", "moduleEmAgentGenericTrap"),
        ("PCUBE-SE-MIB", "linkModeSniffingTrap"),
        ("PCUBE-SE-MIB", "moduleRedundancyReadyTrap"),
        ("PCUBE-SE-MIB", "moduleRedundantConfigurationMismatchTrap"),
        ("PCUBE-SE-MIB", "moduleLostRedundancyTrap"),
        ("PCUBE-SE-MIB", "moduleSmConnectionDownTrap"),
        ("PCUBE-SE-MIB", "moduleSmConnectionUpTrap"),
        ("PCUBE-SE-MIB", "moduleOperStatusChangeTrap"),
        ("PCUBE-SE-MIB", "portOperStatusChangeTrap"),
        ("PCUBE-SE-MIB", "chassisLineFeedAlarmOnTrap"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryDiscardingReportsTrap"),
        ("PCUBE-SE-MIB", "rdrFormatterCategoryStoppedDiscardingReportsTrap"),
        ("PCUBE-SE-MIB", "sessionStartedTrap"),
        ("PCUBE-SE-MIB", "sessionEndedTrap"),
        ("PCUBE-SE-MIB", "sessionDeniedAccessTrap"),
        ("PCUBE-SE-MIB", "sessionBadLoginTrap"),
        ("PCUBE-SE-MIB", "illegalSubscriberMappingTrap"),
        ("PCUBE-SE-MIB", "loggerLineAttackLogFullTrap"),
        ("PCUBE-SE-MIB", "vasServerOpertionalStatusChangeTrap"),
        ("PCUBE-SE-MIB", "pullRequestRetryFailedTrap"),
        ("PCUBE-SE-MIB", "mplsVpnTotalHWMappingsThresholdExceededTrap"))
)
if mibBuilder.loadTexts:
    pcubeSeEventsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pcubeSeEventsGroupRev1.setDescription("Pcube notifications.")


# Agent capabilities


# Module compliance

pcubeCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 2, 1)
)
pcubeCompliance.setObjects(
      *(("PCUBE-SE-MIB", "pcubeSystemGroup"),
        ("PCUBE-SE-MIB", "pcubeChassisGroup"),
        ("PCUBE-SE-MIB", "pcuebModuleGroup"),
        ("PCUBE-SE-MIB", "pcubeLinkGroup"),
        ("PCUBE-SE-MIB", "pcubeDiskGroup"),
        ("PCUBE-SE-MIB", "pcubeRdrFormatterGroup"),
        ("PCUBE-SE-MIB", "pcubeLoggerGroup"),
        ("PCUBE-SE-MIB", "pcubeSubscribersGroup"),
        ("PCUBE-SE-MIB", "pcubeTrafficProcessorGroup"),
        ("PCUBE-SE-MIB", "pcubePortGroup"),
        ("PCUBE-SE-MIB", "pcubeTxQueuesGroup"),
        ("PCUBE-SE-MIB", "pcubeGlobalControllersGroup"),
        ("PCUBE-SE-MIB", "pcubeApplicationGroup"),
        ("PCUBE-SE-MIB", "pcubeTrafficCountersGroup"),
        ("PCUBE-SE-MIB", "pcubeAttackGroup"),
        ("PCUBE-SE-MIB", "pcubeVasTrafficForwardingGroup"),
        ("PCUBE-SE-MIB", "pcubeTrapObjectsGroup"),
        ("PCUBE-SE-MIB", "pcubeMplsVpnAutoLearnGroup"),
        ("PCUBE-SE-MIB", "pcubeSeEventsGroup"))
)
if mibBuilder.loadTexts:
    pcubeCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    pcubeCompliance.setDescription("A compliance statement defined in this MIB module, for SCE SNMP agents. with old deprectated groups. This compliance includes deprecated groups.")

pcubeComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5655, 2, 3, 1, 2, 2)
)
pcubeComplianceRev1.setObjects(
      *(("PCUBE-SE-MIB", "pcubeSystemGroup"),
        ("PCUBE-SE-MIB", "pcubeChassisGroup"),
        ("PCUBE-SE-MIB", "pcuebModuleGroup"),
        ("PCUBE-SE-MIB", "pcubeLinkGroup"),
        ("PCUBE-SE-MIB", "pcubeDiskGroup"),
        ("PCUBE-SE-MIB", "pcubeRdrFormatterGroup"),
        ("PCUBE-SE-MIB", "pcubeLoggerGroup"),
        ("PCUBE-SE-MIB", "pcubeSubscribersGroup"),
        ("PCUBE-SE-MIB", "pcubeTrafficProcessorGroup"),
        ("PCUBE-SE-MIB", "pcubePortGroup"),
        ("PCUBE-SE-MIB", "pcubeTxQueuesGroup"),
        ("PCUBE-SE-MIB", "pcubeGlobalControllersGroup"),
        ("PCUBE-SE-MIB", "pcubeApplicationGroup"),
        ("PCUBE-SE-MIB", "pcubeTrafficCountersGroup"),
        ("PCUBE-SE-MIB", "pcubeAttackGroup"),
        ("PCUBE-SE-MIB", "pcubeVasTrafficForwardingGroup"),
        ("PCUBE-SE-MIB", "pcubeTrapObjectsGroup"),
        ("PCUBE-SE-MIB", "pcubeMplsVpnAutoLearnGroup"),
        ("PCUBE-SE-MIB", "pcubeSeEventsGroupRev1"))
)
if mibBuilder.loadTexts:
    pcubeComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pcubeComplianceRev1.setDescription("A compliance statement defined in this MIB module, for SCE SNMP agents.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "PCUBE-SE-MIB",
    **{"LinkModeType": LinkModeType,
       "pcubeSeMIB": pcubeSeMIB,
       "pcubeSeConformance": pcubeSeConformance,
       "pcubeSeGroups": pcubeSeGroups,
       "pcubeSystemGroup": pcubeSystemGroup,
       "pcubeChassisGroup": pcubeChassisGroup,
       "pcuebModuleGroup": pcuebModuleGroup,
       "pcubeLinkGroup": pcubeLinkGroup,
       "pcubeDiskGroup": pcubeDiskGroup,
       "pcubeRdrFormatterGroup": pcubeRdrFormatterGroup,
       "pcubeLoggerGroup": pcubeLoggerGroup,
       "pcubeSubscribersGroup": pcubeSubscribersGroup,
       "pcubeTrafficProcessorGroup": pcubeTrafficProcessorGroup,
       "pcubePortGroup": pcubePortGroup,
       "pcubeTxQueuesGroup": pcubeTxQueuesGroup,
       "pcubeGlobalControllersGroup": pcubeGlobalControllersGroup,
       "pcubeApplicationGroup": pcubeApplicationGroup,
       "pcubeTrafficCountersGroup": pcubeTrafficCountersGroup,
       "pcubeAttackGroup": pcubeAttackGroup,
       "pcubeVasTrafficForwardingGroup": pcubeVasTrafficForwardingGroup,
       "pcubeMplsVpnAutoLearnGroup": pcubeMplsVpnAutoLearnGroup,
       "pcubeTrapObjectsGroup": pcubeTrapObjectsGroup,
       "pcubeSeCompliances": pcubeSeCompliances,
       "pcubeCompliance": pcubeCompliance,
       "pcubeComplianceRev1": pcubeComplianceRev1,
       "pcubeSeEventsGroup": pcubeSeEventsGroup,
       "pcubeSeEventsGroupRev1": pcubeSeEventsGroupRev1,
       "pcubeSeEvents": pcubeSeEvents,
       "operationalStatusOperationalTrap": operationalStatusOperationalTrap,
       "operationalStatusWarningTrap": operationalStatusWarningTrap,
       "operationalStatusFailureTrap": operationalStatusFailureTrap,
       "systemResetTrap": systemResetTrap,
       "chassisTempAlarmOnTrap": chassisTempAlarmOnTrap,
       "chassisTempAlarmOffTrap": chassisTempAlarmOffTrap,
       "chassisVoltageAlarmOnTrap": chassisVoltageAlarmOnTrap,
       "chassisFansAlarmOnTrap": chassisFansAlarmOnTrap,
       "chassisPowerSupplyAlarmOnTrap": chassisPowerSupplyAlarmOnTrap,
       "rdrActiveConnectionTrap": rdrActiveConnectionTrap,
       "rdrNoActiveConnectionTrap": rdrNoActiveConnectionTrap,
       "rdrConnectionUpTrap": rdrConnectionUpTrap,
       "rdrConnectionDownTrap": rdrConnectionDownTrap,
       "telnetSessionStartedTrap": telnetSessionStartedTrap,
       "telnetSessionEndedTrap": telnetSessionEndedTrap,
       "telnetSessionDeniedAccessTrap": telnetSessionDeniedAccessTrap,
       "telnetSessionBadLoginTrap": telnetSessionBadLoginTrap,
       "loggerUserLogIsFullTrap": loggerUserLogIsFullTrap,
       "sntpClockDriftWarnTrap": sntpClockDriftWarnTrap,
       "linkModeBypassTrap": linkModeBypassTrap,
       "linkModeForwardingTrap": linkModeForwardingTrap,
       "linkModeCutoffTrap": linkModeCutoffTrap,
       "pcubeSeEventGenericString1": pcubeSeEventGenericString1,
       "pcubeSeEventGenericString2": pcubeSeEventGenericString2,
       "moduleAttackFilterActivatedTrap": moduleAttackFilterActivatedTrap,
       "moduleAttackFilterDeactivatedTrap": moduleAttackFilterDeactivatedTrap,
       "moduleEmAgentGenericTrap": moduleEmAgentGenericTrap,
       "linkModeSniffingTrap": linkModeSniffingTrap,
       "moduleRedundancyReadyTrap": moduleRedundancyReadyTrap,
       "moduleRedundantConfigurationMismatchTrap": moduleRedundantConfigurationMismatchTrap,
       "moduleLostRedundancyTrap": moduleLostRedundancyTrap,
       "moduleSmConnectionDownTrap": moduleSmConnectionDownTrap,
       "moduleSmConnectionUpTrap": moduleSmConnectionUpTrap,
       "moduleOperStatusChangeTrap": moduleOperStatusChangeTrap,
       "portOperStatusChangeTrap": portOperStatusChangeTrap,
       "chassisLineFeedAlarmOnTrap": chassisLineFeedAlarmOnTrap,
       "rdrFormatterCategoryDiscardingReportsTrap": rdrFormatterCategoryDiscardingReportsTrap,
       "rdrFormatterCategoryStoppedDiscardingReportsTrap": rdrFormatterCategoryStoppedDiscardingReportsTrap,
       "sessionStartedTrap": sessionStartedTrap,
       "sessionEndedTrap": sessionEndedTrap,
       "sessionDeniedAccessTrap": sessionDeniedAccessTrap,
       "sessionBadLoginTrap": sessionBadLoginTrap,
       "illegalSubscriberMappingTrap": illegalSubscriberMappingTrap,
       "loggerLineAttackLogFullTrap": loggerLineAttackLogFullTrap,
       "vasServerOpertionalStatusChangeTrap": vasServerOpertionalStatusChangeTrap,
       "pullRequestNumber": pullRequestNumber,
       "pullRequestRetryFailedTrap": pullRequestRetryFailedTrap,
       "mplsVpnTotalHWMappingsThresholdExceededTrap": mplsVpnTotalHWMappingsThresholdExceededTrap,
       "pcubeSEObjs": pcubeSEObjs,
       "systemGrp": systemGrp,
       "sysOperationalStatus": sysOperationalStatus,
       "sysFailureRecovery": sysFailureRecovery,
       "sysVersion": sysVersion,
       "pchassisGrp": pchassisGrp,
       "pchassisSysType": pchassisSysType,
       "pchassisPowerSupplyAlarm": pchassisPowerSupplyAlarm,
       "pchassisFansAlarm": pchassisFansAlarm,
       "pchassisTempAlarm": pchassisTempAlarm,
       "pchassisVoltageAlarm": pchassisVoltageAlarm,
       "pchassisNumSlots": pchassisNumSlots,
       "pchassisSlotConfig": pchassisSlotConfig,
       "pchassisPsuType": pchassisPsuType,
       "pchassisLineFeedAlarm": pchassisLineFeedAlarm,
       "pmoduleGrp": pmoduleGrp,
       "pmoduleTable": pmoduleTable,
       "pmoduleEntry": pmoduleEntry,
       "pmoduleIndex": pmoduleIndex,
       "pmoduleType": pmoduleType,
       "pmoduleNumTrafficProcessors": pmoduleNumTrafficProcessors,
       "pmoduleSlotNum": pmoduleSlotNum,
       "pmoduleHwVersion": pmoduleHwVersion,
       "pmoduleNumPorts": pmoduleNumPorts,
       "pmoduleNumLinks": pmoduleNumLinks,
       "pmoduleConnectionMode": pmoduleConnectionMode,
       "pmoduleSerialNumber": pmoduleSerialNumber,
       "pmoduleUpStreamAttackFilteringTime": pmoduleUpStreamAttackFilteringTime,
       "pmoduleUpStreamLastAttackFilteringTime": pmoduleUpStreamLastAttackFilteringTime,
       "pmoduleDownStreamAttackFilteringTime": pmoduleDownStreamAttackFilteringTime,
       "pmoduleDownStreamLastAttackFilteringTime": pmoduleDownStreamLastAttackFilteringTime,
       "pmoduleAttackObjectsClearTime": pmoduleAttackObjectsClearTime,
       "pmoduleAdminStatus": pmoduleAdminStatus,
       "pmoduleOperStatus": pmoduleOperStatus,
       "linkGrp": linkGrp,
       "linkTable": linkTable,
       "linkEntry": linkEntry,
       "linkModuleIndex": linkModuleIndex,
       "linkIndex": linkIndex,
       "linkAdminModeOnActive": linkAdminModeOnActive,
       "linkAdminModeOnFailure": linkAdminModeOnFailure,
       "linkOperMode": linkOperMode,
       "linkStatusReflectionEnable": linkStatusReflectionEnable,
       "linkSubscriberSidePortIndex": linkSubscriberSidePortIndex,
       "linkNetworkSidePortIndex": linkNetworkSidePortIndex,
       "diskGrp": diskGrp,
       "diskNumUsedBytes": diskNumUsedBytes,
       "diskNumFreeBytes": diskNumFreeBytes,
       "rdrFormatterGrp": rdrFormatterGrp,
       "rdrFormatterEnable": rdrFormatterEnable,
       "rdrFormatterDestTable": rdrFormatterDestTable,
       "rdrFormatterDestEntry": rdrFormatterDestEntry,
       "rdrFormatterDestIPAddr": rdrFormatterDestIPAddr,
       "rdrFormatterDestPort": rdrFormatterDestPort,
       "rdrFormatterDestPriority": rdrFormatterDestPriority,
       "rdrFormatterDestStatus": rdrFormatterDestStatus,
       "rdrFormatterDestConnectionStatus": rdrFormatterDestConnectionStatus,
       "rdrFormatterDestNumReportsSent": rdrFormatterDestNumReportsSent,
       "rdrFormatterDestNumReportsDiscarded": rdrFormatterDestNumReportsDiscarded,
       "rdrFormatterDestReportRate": rdrFormatterDestReportRate,
       "rdrFormatterDestReportRatePeak": rdrFormatterDestReportRatePeak,
       "rdrFormatterDestReportRatePeakTime": rdrFormatterDestReportRatePeakTime,
       "rdrFormatterNumReportsSent": rdrFormatterNumReportsSent,
       "rdrFormatterNumReportsDiscarded": rdrFormatterNumReportsDiscarded,
       "rdrFormatterClearCountersTime": rdrFormatterClearCountersTime,
       "rdrFormatterReportRate": rdrFormatterReportRate,
       "rdrFormatterReportRatePeak": rdrFormatterReportRatePeak,
       "rdrFormatterReportRatePeakTime": rdrFormatterReportRatePeakTime,
       "rdrFormatterProtocol": rdrFormatterProtocol,
       "rdrFormatterForwardingMode": rdrFormatterForwardingMode,
       "rdrFormatterCategoryTable": rdrFormatterCategoryTable,
       "rdrFormatterCategoryEntry": rdrFormatterCategoryEntry,
       "rdrFormatterCategoryIndex": rdrFormatterCategoryIndex,
       "rdrFormatterCategoryName": rdrFormatterCategoryName,
       "rdrFormatterCategoryNumReportsSent": rdrFormatterCategoryNumReportsSent,
       "rdrFormatterCategoryNumReportsDiscarded": rdrFormatterCategoryNumReportsDiscarded,
       "rdrFormatterCategoryReportRate": rdrFormatterCategoryReportRate,
       "rdrFormatterCategoryReportRatePeak": rdrFormatterCategoryReportRatePeak,
       "rdrFormatterCategoryReportRatePeakTime": rdrFormatterCategoryReportRatePeakTime,
       "rdrFormatterCategoryNumReportsQueued": rdrFormatterCategoryNumReportsQueued,
       "rdrFormatterCategoryDestTable": rdrFormatterCategoryDestTable,
       "rdrFormatterCategoryDestEntry": rdrFormatterCategoryDestEntry,
       "rdrFormatterCategoryDestPriority": rdrFormatterCategoryDestPriority,
       "rdrFormatterCategoryDestStatus": rdrFormatterCategoryDestStatus,
       "loggerGrp": loggerGrp,
       "loggerUserLogEnable": loggerUserLogEnable,
       "loggerUserLogNumInfo": loggerUserLogNumInfo,
       "loggerUserLogNumWarning": loggerUserLogNumWarning,
       "loggerUserLogNumError": loggerUserLogNumError,
       "loggerUserLogNumFatal": loggerUserLogNumFatal,
       "loggerUserLogClearCountersTime": loggerUserLogClearCountersTime,
       "subscribersGrp": subscribersGrp,
       "subscribersInfoTable": subscribersInfoTable,
       "subscribersInfoEntry": subscribersInfoEntry,
       "subscribersNumIntroduced": subscribersNumIntroduced,
       "subscribersNumFree": subscribersNumFree,
       "subscribersNumIpAddrMappings": subscribersNumIpAddrMappings,
       "subscribersNumIpAddrMappingsFree": subscribersNumIpAddrMappingsFree,
       "subscribersNumIpRangeMappings": subscribersNumIpRangeMappings,
       "subscribersNumIpRangeMappingsFree": subscribersNumIpRangeMappingsFree,
       "subscribersNumVlanMappings": subscribersNumVlanMappings,
       "subscribersNumVlanMappingsFree": subscribersNumVlanMappingsFree,
       "subscribersNumActive": subscribersNumActive,
       "subscribersNumActivePeak": subscribersNumActivePeak,
       "subscribersNumActivePeakTime": subscribersNumActivePeakTime,
       "subscribersNumUpdates": subscribersNumUpdates,
       "subscribersCountersClearTime": subscribersCountersClearTime,
       "subscribersNumTpIpRanges": subscribersNumTpIpRanges,
       "subscribersNumTpIpRangesFree": subscribersNumTpIpRangesFree,
       "subscribersNumAnonymous": subscribersNumAnonymous,
       "subscribersNumWithSessions": subscribersNumWithSessions,
       "subscribersPropertiesTable": subscribersPropertiesTable,
       "subscribersPropertiesEntry": subscribersPropertiesEntry,
       "spIndex": spIndex,
       "spName": spName,
       "spType": spType,
       "subscribersPropertiesValueTable": subscribersPropertiesValueTable,
       "subscribersPropertiesValueEntry": subscribersPropertiesValueEntry,
       "spvIndex": spvIndex,
       "spvSubName": spvSubName,
       "spvPropertyName": spvPropertyName,
       "spvRowStatus": spvRowStatus,
       "spvPropertyStringValue": spvPropertyStringValue,
       "spvPropertyUintValue": spvPropertyUintValue,
       "spvPropertyCounter64Value": spvPropertyCounter64Value,
       "trafficProcessorGrp": trafficProcessorGrp,
       "tpInfoTable": tpInfoTable,
       "tpInfoEntry": tpInfoEntry,
       "tpModuleIndex": tpModuleIndex,
       "tpIndex": tpIndex,
       "tpTotalNumHandledPackets": tpTotalNumHandledPackets,
       "tpTotalNumHandledFlows": tpTotalNumHandledFlows,
       "tpNumActiveFlows": tpNumActiveFlows,
       "tpNumActiveFlowsPeak": tpNumActiveFlowsPeak,
       "tpNumActiveFlowsPeakTime": tpNumActiveFlowsPeakTime,
       "tpNumTcpActiveFlows": tpNumTcpActiveFlows,
       "tpNumTcpActiveFlowsPeak": tpNumTcpActiveFlowsPeak,
       "tpNumTcpActiveFlowsPeakTime": tpNumTcpActiveFlowsPeakTime,
       "tpNumUdpActiveFlows": tpNumUdpActiveFlows,
       "tpNumUdpActiveFlowsPeak": tpNumUdpActiveFlowsPeak,
       "tpNumUdpActiveFlowsPeakTime": tpNumUdpActiveFlowsPeakTime,
       "tpNumNonTcpUdpActiveFlows": tpNumNonTcpUdpActiveFlows,
       "tpNumNonTcpUdpActiveFlowsPeak": tpNumNonTcpUdpActiveFlowsPeak,
       "tpNumNonTcpUdpActiveFlowsPeakTime": tpNumNonTcpUdpActiveFlowsPeakTime,
       "tpTotalNumBlockedPackets": tpTotalNumBlockedPackets,
       "tpTotalNumBlockedFlows": tpTotalNumBlockedFlows,
       "tpTotalNumDiscardedPacketsDueToBwLimit": tpTotalNumDiscardedPacketsDueToBwLimit,
       "tpTotalNumWredDiscardedPackets": tpTotalNumWredDiscardedPackets,
       "tpTotalNumFragments": tpTotalNumFragments,
       "tpTotalNumNonIpPackets": tpTotalNumNonIpPackets,
       "tpTotalNumIpCrcErrPackets": tpTotalNumIpCrcErrPackets,
       "tpTotalNumIpLengthErrPackets": tpTotalNumIpLengthErrPackets,
       "tpTotalNumIpBroadcastPackets": tpTotalNumIpBroadcastPackets,
       "tpTotalNumTtlErrPackets": tpTotalNumTtlErrPackets,
       "tpTotalNumTcpUdpCrcErrPackets": tpTotalNumTcpUdpCrcErrPackets,
       "tpClearCountersTime": tpClearCountersTime,
       "tpHandledPacketsRate": tpHandledPacketsRate,
       "tpHandledPacketsRatePeak": tpHandledPacketsRatePeak,
       "tpHandledPacketsRatePeakTime": tpHandledPacketsRatePeakTime,
       "tpHandledFlowsRate": tpHandledFlowsRate,
       "tpHandledFlowsRatePeak": tpHandledFlowsRatePeak,
       "tpHandledFlowsRatePeakTime": tpHandledFlowsRatePeakTime,
       "tpCpuUtilization": tpCpuUtilization,
       "tpCpuUtilizationPeak": tpCpuUtilizationPeak,
       "tpCpuUtilizationPeakTime": tpCpuUtilizationPeakTime,
       "tpFlowsCapacityUtilization": tpFlowsCapacityUtilization,
       "tpFlowsCapacityUtilizationPeak": tpFlowsCapacityUtilizationPeak,
       "tpFlowsCapacityUtilizationPeakTime": tpFlowsCapacityUtilizationPeakTime,
       "tpServiceLoss": tpServiceLoss,
       "pportGrp": pportGrp,
       "pportTable": pportTable,
       "pportEntry": pportEntry,
       "pportModuleIndex": pportModuleIndex,
       "pportIndex": pportIndex,
       "pportType": pportType,
       "pportNumTxQueues": pportNumTxQueues,
       "pportIfIndex": pportIfIndex,
       "pportAdminSpeed": pportAdminSpeed,
       "pportAdminDuplex": pportAdminDuplex,
       "pportOperDuplex": pportOperDuplex,
       "pportLinkIndex": pportLinkIndex,
       "pportOperStatus": pportOperStatus,
       "txQueuesGrp": txQueuesGrp,
       "txQueuesTable": txQueuesTable,
       "txQueuesEntry": txQueuesEntry,
       "txQueuesModuleIndex": txQueuesModuleIndex,
       "txQueuesPortIndex": txQueuesPortIndex,
       "txQueuesQueueIndex": txQueuesQueueIndex,
       "txQueuesDescription": txQueuesDescription,
       "txQueuesBandwidth": txQueuesBandwidth,
       "txQueuesUtilization": txQueuesUtilization,
       "txQueuesUtilizationPeak": txQueuesUtilizationPeak,
       "txQueuesUtilizationPeakTime": txQueuesUtilizationPeakTime,
       "txQueuesClearCountersTime": txQueuesClearCountersTime,
       "txQueuesDroppedBytes": txQueuesDroppedBytes,
       "globalControllersGrp": globalControllersGrp,
       "globalControllersTable": globalControllersTable,
       "globalControllersEntry": globalControllersEntry,
       "globalControllersModuleIndex": globalControllersModuleIndex,
       "globalControllersPortIndex": globalControllersPortIndex,
       "globalControllersIndex": globalControllersIndex,
       "globalControllersDescription": globalControllersDescription,
       "globalControllersBandwidth": globalControllersBandwidth,
       "globalControllersUtilization": globalControllersUtilization,
       "globalControllersUtilizationPeak": globalControllersUtilizationPeak,
       "globalControllersUtilizationPeakTime": globalControllersUtilizationPeakTime,
       "globalControllersClearCountersTime": globalControllersClearCountersTime,
       "globalControllersDroppedBytes": globalControllersDroppedBytes,
       "applicationGrp": applicationGrp,
       "appInfoTable": appInfoTable,
       "appInfoEntry": appInfoEntry,
       "appName": appName,
       "appDescription": appDescription,
       "appVersion": appVersion,
       "appPropertiesTable": appPropertiesTable,
       "appPropertiesEntry": appPropertiesEntry,
       "apIndex": apIndex,
       "apName": apName,
       "apType": apType,
       "appPropertiesValueTable": appPropertiesValueTable,
       "appPropertiesValueEntry": appPropertiesValueEntry,
       "apvIndex": apvIndex,
       "apvPropertyName": apvPropertyName,
       "apvRowStatus": apvRowStatus,
       "apvPropertyStringValue": apvPropertyStringValue,
       "apvPropertyUintValue": apvPropertyUintValue,
       "apvPropertyCounter64Value": apvPropertyCounter64Value,
       "trafficCountersGrp": trafficCountersGrp,
       "trafficCountersTable": trafficCountersTable,
       "trafficCountersEntry": trafficCountersEntry,
       "trafficCounterIndex": trafficCounterIndex,
       "trafficCounterValue": trafficCounterValue,
       "trafficCounterName": trafficCounterName,
       "trafficCounterType": trafficCounterType,
       "attackGrp": attackGrp,
       "attackTypeTable": attackTypeTable,
       "attackTypeEntry": attackTypeEntry,
       "attackTypeIndex": attackTypeIndex,
       "attackTypeName": attackTypeName,
       "attackTypeCurrentNumAttacks": attackTypeCurrentNumAttacks,
       "attackTypeTotalNumAttacks": attackTypeTotalNumAttacks,
       "attackTypeTotalNumFlows": attackTypeTotalNumFlows,
       "attackTypeTotalNumSeconds": attackTypeTotalNumSeconds,
       "vasTrafficForwardingGrp": vasTrafficForwardingGrp,
       "vasServerTable": vasServerTable,
       "vasServerEntry": vasServerEntry,
       "vasServerIndex": vasServerIndex,
       "vasServerId": vasServerId,
       "vasServerAdminStatus": vasServerAdminStatus,
       "vasServerOperStatus": vasServerOperStatus,
       "mplsVpnAutoLearnGrp": mplsVpnAutoLearnGrp,
       "mplsVpnSoftwareCountersTable": mplsVpnSoftwareCountersTable,
       "mplsVpnSoftwareCountersEntry": mplsVpnSoftwareCountersEntry,
       "mplsVpnMaxHWMappings": mplsVpnMaxHWMappings,
       "mplsVpnCurrentHWMappings": mplsVpnCurrentHWMappings}
)
