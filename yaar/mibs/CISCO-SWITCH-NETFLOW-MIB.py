# SNMP MIB module (CISCO-SWITCH-NETFLOW-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-NETFLOW-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:21 2026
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

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalDescr,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalDescr",
    "entPhysicalIndex")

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

ciscoSwitchNetflowMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737)
)
if mibBuilder.loadTexts:
    ciscoSwitchNetflowMIB.setRevisions(
        ("2010-05-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSwitchNetflowMIB.setLastUpdated("201005260000Z")
if mibBuilder.loadTexts:
    ciscoSwitchNetflowMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchNetflowMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchNetflowMIB.setDescription("This MIB module defines management objects for the Netflow features on Cisco Layer 2 and Layer 3 devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CsnNetflowDirectionTypes(TextualConvention, Integer32):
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
          ("ingress", 2),
          ("egress", 3),
          ("ingressAndEgress", 4))
    )

    if mibBuilder.loadTexts:
        description = "Defines the various Netflow direction types. 'none' - no Netflow direction is supported. 'ingress' - Netflow direction is ingress. 'egress' - Netflow direction is egress. 'ingressAndEgress' - Netflow direction is both ingress and egress."


# MIB Managed Objects in the order of their OIDs

_CiscoSwitchNetflowMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSwitchNetflowMIBNotifs = _CiscoSwitchNetflowMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 0)
)
_CiscoSwitchNetflowMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSwitchNetflowMIBObjects = _CiscoSwitchNetflowMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1)
)
_CsnAccounting_ObjectIdentity = ObjectIdentity
csnAccounting = _CsnAccounting_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1)
)
_CsnAccGlobal_ObjectIdentity = ObjectIdentity
csnAccGlobal = _CsnAccGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 1)
)
_CsnNetflowDirectionType_Type = CsnNetflowDirectionTypes
_CsnNetflowDirectionType_Object = MibScalar
csnNetflowDirectionType = _CsnNetflowDirectionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 1, 1),
    _CsnNetflowDirectionType_Type()
)
csnNetflowDirectionType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csnNetflowDirectionType.setStatus("current")
if mibBuilder.loadTexts:
    csnNetflowDirectionType.setDescription("This object specifies the direction type of Netflow enabled on this system.")
_CsnAccNotifControl_ObjectIdentity = ObjectIdentity
csnAccNotifControl = _CsnAccNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 2)
)
_CsnUsageThreshExceedNotifEnable_Type = TruthValue
_CsnUsageThreshExceedNotifEnable_Object = MibScalar
csnUsageThreshExceedNotifEnable = _CsnUsageThreshExceedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 2, 1),
    _CsnUsageThreshExceedNotifEnable_Type()
)
csnUsageThreshExceedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csnUsageThreshExceedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageThreshExceedNotifEnable.setDescription("This object specifies whether the system produces the csnUsageThreshExceededNotif. A 'false' value will prevent csnUsageThreshExceededNotif notifications from being generated by this system.")
_CshAccUsageThresh_ObjectIdentity = ObjectIdentity
cshAccUsageThresh = _CshAccUsageThresh_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 3)
)
_CsnUsageThreshTable_Object = MibTable
csnUsageThreshTable = _CsnUsageThreshTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    csnUsageThreshTable.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageThreshTable.setDescription("A table containing Netflow table usage monitoring configuration information.")
_CsnUsageThreshEntry_Object = MibTableRow
csnUsageThreshEntry = _CsnUsageThreshEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 3, 1, 1)
)
csnUsageThreshEntry.setIndexNames(
    (0, "CISCO-SWITCH-NETFLOW-MIB", "csnUsageDirection"),
)
if mibBuilder.loadTexts:
    csnUsageThreshEntry.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageThreshEntry.setDescription("A conceptual row of csnUsageThreshTable, containing the Netflow table usage monitoring configuration information.")
_CsnUsageDirection_Type = CsnNetflowDirectionTypes
_CsnUsageDirection_Object = MibTableColumn
csnUsageDirection = _CsnUsageDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 3, 1, 1, 1),
    _CsnUsageDirection_Type()
)
csnUsageDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csnUsageDirection.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageDirection.setDescription("This object specifies the direction of Netflow on the system.")
_CsnUsageThreshold_Type = Percent
_CsnUsageThreshold_Object = MibTableColumn
csnUsageThreshold = _CsnUsageThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 3, 1, 1, 2),
    _CsnUsageThreshold_Type()
)
csnUsageThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csnUsageThreshold.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageThreshold.setDescription("This object specifies the Netflow table usage threshold in percentage value. When the value of this object is set to zero, Netflow table usage monitoring is disabled. When the value of this object is set to greater than zero, Netflow table usage monitoring is enabled.")


class _CsnUsageInterval_Type(Unsigned32):
    """Custom type csnUsageInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CsnUsageInterval_Type.__name__ = "Unsigned32"
_CsnUsageInterval_Object = MibTableColumn
csnUsageInterval = _CsnUsageInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 3, 1, 1, 3),
    _CsnUsageInterval_Type()
)
csnUsageInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csnUsageInterval.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    csnUsageInterval.setDescription("This object specifies the interval in seconds over which the Netflow table usage (the value of csnUtilization) will be compared against the threshold specified by csnUsageThreshold.")
_CsnAccUtilization_ObjectIdentity = ObjectIdentity
csnAccUtilization = _CsnAccUtilization_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 4)
)
_CsnUtilizationTable_Object = MibTable
csnUtilizationTable = _CsnUtilizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    csnUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    csnUtilizationTable.setDescription("A table containing Netflow table utilization information of each switching engine and a Newflow direction type.")
_CsnUtilizationEntry_Object = MibTableRow
csnUtilizationEntry = _CsnUtilizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 4, 1, 1)
)
csnUtilizationEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-NETFLOW-MIB", "csnUsageDirection"),
)
if mibBuilder.loadTexts:
    csnUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    csnUtilizationEntry.setDescription("A conceptual row of csnUtilizationTable, containing the Netflow table utilization information for a particular switching engine and a particular Netflow type.")
_CsnUtilization_Type = Percent
_CsnUtilization_Object = MibTableColumn
csnUtilization = _CsnUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 4, 1, 1, 1),
    _CsnUtilization_Type()
)
csnUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csnUtilization.setStatus("current")
if mibBuilder.loadTexts:
    csnUtilization.setDescription("This object indicates the percentage of Netflow table utilization.")
_CsnAccNetflowTableSize_ObjectIdentity = ObjectIdentity
csnAccNetflowTableSize = _CsnAccNetflowTableSize_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 5)
)
_CsnNetflowTableSizeTable_Object = MibTable
csnNetflowTableSizeTable = _CsnNetflowTableSizeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    csnNetflowTableSizeTable.setStatus("current")
if mibBuilder.loadTexts:
    csnNetflowTableSizeTable.setDescription("A table containing Netflow table size information of each Netflow type supported in the system.")
_CsnNetflowTableSizeEntry_Object = MibTableRow
csnNetflowTableSizeEntry = _CsnNetflowTableSizeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 5, 1, 1)
)
csnNetflowTableSizeEntry.setIndexNames(
    (0, "CISCO-SWITCH-NETFLOW-MIB", "csnUsageDirection"),
)
if mibBuilder.loadTexts:
    csnNetflowTableSizeEntry.setStatus("current")
if mibBuilder.loadTexts:
    csnNetflowTableSizeEntry.setDescription("A conceptual row of csnNetflowTableSizeTable, containing the Netflow table size information for a particular Netflow type.")
_CsnNetflowTableTotalEntries_Type = Unsigned32
_CsnNetflowTableTotalEntries_Object = MibTableColumn
csnNetflowTableTotalEntries = _CsnNetflowTableTotalEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 5, 1, 1, 1),
    _CsnNetflowTableTotalEntries_Type()
)
csnNetflowTableTotalEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csnNetflowTableTotalEntries.setStatus("current")
if mibBuilder.loadTexts:
    csnNetflowTableTotalEntries.setDescription("This object indicates the total number of entries in the Netflow table for a particular Netflow direction type.")
_CsnAccSampler_ObjectIdentity = ObjectIdentity
csnAccSampler = _CsnAccSampler_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 6)
)
_CsnSamplerTotal_Type = Unsigned32
_CsnSamplerTotal_Object = MibScalar
csnSamplerTotal = _CsnSamplerTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 6, 1),
    _CsnSamplerTotal_Type()
)
csnSamplerTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csnSamplerTotal.setStatus("current")
if mibBuilder.loadTexts:
    csnSamplerTotal.setDescription("This object indicates the total number of Netflow samplers in the device.")
_CsnSamplerAvailable_Type = Unsigned32
_CsnSamplerAvailable_Object = MibScalar
csnSamplerAvailable = _CsnSamplerAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 1, 1, 6, 2),
    _CsnSamplerAvailable_Type()
)
csnSamplerAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csnSamplerAvailable.setStatus("current")
if mibBuilder.loadTexts:
    csnSamplerAvailable.setDescription("This object indicates the number of Netflow samplers available in the system.")
_CiscoSwitchNetflowMIBConform_ObjectIdentity = ObjectIdentity
ciscoSwitchNetflowMIBConform = _CiscoSwitchNetflowMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2)
)
_CsnMIBCompliances_ObjectIdentity = ObjectIdentity
csnMIBCompliances = _CsnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 1)
)
_CsnMIBGroups_ObjectIdentity = ObjectIdentity
csnMIBGroups = _CsnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2)
)

# Managed Objects groups

csnGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 1)
)
csnGlobalGroup.setObjects(
    ("CISCO-SWITCH-NETFLOW-MIB", "csnNetflowDirectionType")
)
if mibBuilder.loadTexts:
    csnGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    csnGlobalGroup.setDescription("A collection of objects providing global Netflow type configuration.")

csnUsageThreshNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 2)
)
csnUsageThreshNotifControlGroup.setObjects(
    ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshExceedNotifEnable")
)
if mibBuilder.loadTexts:
    csnUsageThreshNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageThreshNotifControlGroup.setDescription("A collection of objects providing enabling/disabling of the Netflow table usage threshold notifications.")

csnUsageThreshGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 3)
)
csnUsageThreshGroup.setObjects(
      *(("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshold"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageInterval"))
)
if mibBuilder.loadTexts:
    csnUsageThreshGroup.setStatus("current")
if mibBuilder.loadTexts:
    csnUsageThreshGroup.setDescription("A collection of objects providing Netflow table usage threshold information and configuration.")

csnUtilizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 4)
)
csnUtilizationGroup.setObjects(
    ("CISCO-SWITCH-NETFLOW-MIB", "csnUtilization")
)
if mibBuilder.loadTexts:
    csnUtilizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    csnUtilizationGroup.setDescription("A collection of objects providing Netflow utilization information.")

csnNetflowTableSizeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 6)
)
csnNetflowTableSizeGroup.setObjects(
    ("CISCO-SWITCH-NETFLOW-MIB", "csnNetflowTableTotalEntries")
)
if mibBuilder.loadTexts:
    csnNetflowTableSizeGroup.setStatus("current")
if mibBuilder.loadTexts:
    csnNetflowTableSizeGroup.setDescription("A collection of objects providing Netflow table size information.")

csnSamplerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 7)
)
csnSamplerGroup.setObjects(
      *(("CISCO-SWITCH-NETFLOW-MIB", "csnSamplerTotal"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnSamplerAvailable"))
)
if mibBuilder.loadTexts:
    csnSamplerGroup.setStatus("current")
if mibBuilder.loadTexts:
    csnSamplerGroup.setDescription("A collection of objects providing Netflow sampler information.")


# Notification objects

csnUsageThreshExceededNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 0, 1)
)
csnUsageThreshExceededNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalDescr"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUtilization"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshold"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageInterval"))
)
if mibBuilder.loadTexts:
    csnUsageThreshExceededNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csnUsageThreshExceededNotif.setDescription("A csnUsageThreshExceededNotif is sent if the Netflow table usage has exceeded the configured threshold specified by csnUsageThreshold.")


# Notifications groups

csnUsageThreshNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 2, 5)
)
csnUsageThreshNotifGroup.setObjects(
    ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshExceededNotif")
)
if mibBuilder.loadTexts:
    csnUsageThreshNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csnUsageThreshNotifGroup.setDescription("A collection of notifications providing Netflow table usage threshold exceeded notification.")


# Agent capabilities


# Module compliance

csnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 737, 2, 1, 1)
)
csnMIBCompliance.setObjects(
      *(("CISCO-SWITCH-NETFLOW-MIB", "csnGlobalGroup"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshNotifControlGroup"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshGroup"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUtilizationGroup"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnUsageThreshNotifGroup"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnNetflowTableSizeGroup"),
        ("CISCO-SWITCH-NETFLOW-MIB", "csnSamplerGroup"))
)
if mibBuilder.loadTexts:
    csnMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csnMIBCompliance.setDescription("The compliance statement for CISCO-SWITCH-NETFLOW-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-NETFLOW-MIB",
    **{"CsnNetflowDirectionTypes": CsnNetflowDirectionTypes,
       "ciscoSwitchNetflowMIB": ciscoSwitchNetflowMIB,
       "ciscoSwitchNetflowMIBNotifs": ciscoSwitchNetflowMIBNotifs,
       "csnUsageThreshExceededNotif": csnUsageThreshExceededNotif,
       "ciscoSwitchNetflowMIBObjects": ciscoSwitchNetflowMIBObjects,
       "csnAccounting": csnAccounting,
       "csnAccGlobal": csnAccGlobal,
       "csnNetflowDirectionType": csnNetflowDirectionType,
       "csnAccNotifControl": csnAccNotifControl,
       "csnUsageThreshExceedNotifEnable": csnUsageThreshExceedNotifEnable,
       "cshAccUsageThresh": cshAccUsageThresh,
       "csnUsageThreshTable": csnUsageThreshTable,
       "csnUsageThreshEntry": csnUsageThreshEntry,
       "csnUsageDirection": csnUsageDirection,
       "csnUsageThreshold": csnUsageThreshold,
       "csnUsageInterval": csnUsageInterval,
       "csnAccUtilization": csnAccUtilization,
       "csnUtilizationTable": csnUtilizationTable,
       "csnUtilizationEntry": csnUtilizationEntry,
       "csnUtilization": csnUtilization,
       "csnAccNetflowTableSize": csnAccNetflowTableSize,
       "csnNetflowTableSizeTable": csnNetflowTableSizeTable,
       "csnNetflowTableSizeEntry": csnNetflowTableSizeEntry,
       "csnNetflowTableTotalEntries": csnNetflowTableTotalEntries,
       "csnAccSampler": csnAccSampler,
       "csnSamplerTotal": csnSamplerTotal,
       "csnSamplerAvailable": csnSamplerAvailable,
       "ciscoSwitchNetflowMIBConform": ciscoSwitchNetflowMIBConform,
       "csnMIBCompliances": csnMIBCompliances,
       "csnMIBCompliance": csnMIBCompliance,
       "csnMIBGroups": csnMIBGroups,
       "csnGlobalGroup": csnGlobalGroup,
       "csnUsageThreshNotifControlGroup": csnUsageThreshNotifControlGroup,
       "csnUsageThreshGroup": csnUsageThreshGroup,
       "csnUtilizationGroup": csnUtilizationGroup,
       "csnUsageThreshNotifGroup": csnUsageThreshNotifGroup,
       "csnNetflowTableSizeGroup": csnNetflowTableSizeGroup,
       "csnSamplerGroup": csnSamplerGroup}
)
