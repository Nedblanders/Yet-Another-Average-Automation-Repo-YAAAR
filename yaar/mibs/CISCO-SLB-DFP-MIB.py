# SNMP MIB module (CISCO-SLB-DFP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SLB-DFP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:38 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSlbDfpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 689)
)
if mibBuilder.loadTexts:
    ciscoSlbDfpMIB.setRevisions(
        ("2009-01-29 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSlbDfpMIB.setLastUpdated("200901290000Z")
if mibBuilder.loadTexts:
    ciscoSlbDfpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSlbDfpMIB.setContactInfo("Cisco Systems Customer Service Postal:170 W. Tasman Drive San Jose, CA 95134 USA Tel:+1 800 553-NETS E-mail:cs-asngw@cisco.com")
if mibBuilder.loadTexts:
    ciscoSlbDfpMIB.setDescription("This MIB reports the congestion status of the real server. A server can be in congested state due to high memory consumption, high CPU utilization or high number of clients being served by it. Congestion can cause delay in server response time. DFP (Dynamic Feedback Protocol) weight values are used as a metric to monitor the congestion of the server. This MIB generates notifications when congestion state is detected on the real server. DFP weight is calculated as follows BindingWeight=(Maxbindings-numberOfBindings)/Maxbindings CPUMemWeight=(cpu + mem)/32 Weight = BindingWeight*CPUMemWeight*dfp_max_weight Here, - Maxbindings is the maximum number of bindings allowed on the server. - dfp_max_weight is the maximum possible value of DFP weight (24). - numberOfBindings is the number of mobile bindings currently present with the server. The DFP weight at which congestion is detected is configurable. If the DFP weight of the system falls below this value, then the system is treated as congested and notification is generated.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CslbcDfpValue(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines valid ranges DFP values similar to slbDfpRealWeight object defined in CISCO-SLB-MIB."


# MIB Managed Objects in the order of their OIDs

_CiscoSlbDfpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSlbDfpMIBNotifs = _CiscoSlbDfpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 0)
)
_CiscoSlbDfpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSlbDfpMIBObjects = _CiscoSlbDfpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1)
)


class _CslbcDfpCongestionOnsetThreshold_Type(CslbcDfpValue):
    """Custom type cslbcDfpCongestionOnsetThreshold based on CslbcDfpValue"""
    defaultValue = 0


_CslbcDfpCongestionOnsetThreshold_Type.__name__ = "CslbcDfpValue"
_CslbcDfpCongestionOnsetThreshold_Object = MibScalar
cslbcDfpCongestionOnsetThreshold = _CslbcDfpCongestionOnsetThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 1),
    _CslbcDfpCongestionOnsetThreshold_Type()
)
cslbcDfpCongestionOnsetThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbcDfpCongestionOnsetThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cslbcDfpCongestionOnsetThreshold.setUnits("DFP weight")
if mibBuilder.loadTexts:
    cslbcDfpCongestionOnsetThreshold.setDescription("This object specifes when congestion occurs. When the DFP level of the system drops below this value, the system is marked as congested. This value is same for all the processors.")


class _CslbcDfpCongestionAbateThreshold_Type(CslbcDfpValue):
    """Custom type cslbcDfpCongestionAbateThreshold based on CslbcDfpValue"""
    defaultValue = 0


_CslbcDfpCongestionAbateThreshold_Type.__name__ = "CslbcDfpValue"
_CslbcDfpCongestionAbateThreshold_Object = MibScalar
cslbcDfpCongestionAbateThreshold = _CslbcDfpCongestionAbateThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 2),
    _CslbcDfpCongestionAbateThreshold_Type()
)
cslbcDfpCongestionAbateThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbcDfpCongestionAbateThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cslbcDfpCongestionAbateThreshold.setUnits("DFP weight")
if mibBuilder.loadTexts:
    cslbcDfpCongestionAbateThreshold.setDescription("This object specifies when decongestion occurs. When the DFP level of the system rises above this value, the system is marked as decongested. This value is same for all processors.")


class _CslbcDfpCongestionThresholdType_Type(Integer32):
    """Custom type cslbcDfpCongestionThresholdType based on Integer32"""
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
        *(("reject", 1),
          ("abort", 2),
          ("redirect", 3),
          ("drop", 4))
    )


_CslbcDfpCongestionThresholdType_Type.__name__ = "Integer32"
_CslbcDfpCongestionThresholdType_Object = MibScalar
cslbcDfpCongestionThresholdType = _CslbcDfpCongestionThresholdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 3),
    _CslbcDfpCongestionThresholdType_Type()
)
cslbcDfpCongestionThresholdType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cslbcDfpCongestionThresholdType.setStatus("current")
if mibBuilder.loadTexts:
    cslbcDfpCongestionThresholdType.setDescription("This object specifies the action taken when the congestion threshold is reached. The valid congestion action type are o reject - Incoming registration requests will be rejected when this congestion type is configured. o abort - Registration request being processed will be aborted when this congestion type is configured. o redirect - Incoming registration requests will be redirected to another Home Agent when this congestion type is configured. o drop - Existing idle mobile IP bindings will be dropped when this congestion type is configured. A mobile IP binding is a record present with the server that associates the home address given to the mobile node by its home network with the care of address granted to it by the foreign network while it is roaming. The Home Agent is a real server that maintains mobile bindings.")
_CslbcProcessorDfpValTable_Object = MibTable
cslbcProcessorDfpValTable = _CslbcProcessorDfpValTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 4)
)
if mibBuilder.loadTexts:
    cslbcProcessorDfpValTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValTable.setDescription("This table lists the DFP status for each processor for which DFP weights are monitored.")
_CslbcProcessorDfpValEntry_Object = MibTableRow
cslbcProcessorDfpValEntry = _CslbcProcessorDfpValEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 4, 1)
)
cslbcProcessorDfpValEntry.setIndexNames(
    (0, "CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cslbcProcessorDfpValEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValEntry.setDescription("The entry contains DFP value for one processor. A row is added to this table when congestion needs to be monitored on a processor. Row is deleted when congestion no longer needs to be monitored.")
_CslbcProcessorDfpValPhysicalIndex_Type = EntPhysicalIndexOrZero
_CslbcProcessorDfpValPhysicalIndex_Object = MibTableColumn
cslbcProcessorDfpValPhysicalIndex = _CslbcProcessorDfpValPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 4, 1, 1),
    _CslbcProcessorDfpValPhysicalIndex_Type()
)
cslbcProcessorDfpValPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValPhysicalIndex.setDescription("This element contains the index of the physical entity or identifier of the processor for which the DFP value is maintained.")
_CslbcProcessorDfpValDescription_Type = SnmpAdminString
_CslbcProcessorDfpValDescription_Object = MibTableColumn
cslbcProcessorDfpValDescription = _CslbcProcessorDfpValDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 4, 1, 2),
    _CslbcProcessorDfpValDescription_Type()
)
cslbcProcessorDfpValDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValDescription.setStatus("current")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValDescription.setDescription("This element contains the description for the congestion configured on for processor.")
_CslbcProcessorDfpValDfpValue_Type = CslbcDfpValue
_CslbcProcessorDfpValDfpValue_Object = MibTableColumn
cslbcProcessorDfpValDfpValue = _CslbcProcessorDfpValDfpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 1, 4, 1, 3),
    _CslbcProcessorDfpValDfpValue_Type()
)
cslbcProcessorDfpValDfpValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValDfpValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbcProcessorDfpValDfpValue.setDescription("This object indicates DFP value for the processor.")
_CiscoSlbDfpMIBConform_ObjectIdentity = ObjectIdentity
ciscoSlbDfpMIBConform = _CiscoSlbDfpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2)
)
_CiscoSlbDfpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSlbDfpMIBCompliances = _CiscoSlbDfpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2, 1)
)
_CiscoSlbDfpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSlbDfpMIBGroups = _CiscoSlbDfpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2, 2)
)

# Managed Objects groups

ciscoSlbDfpInstanceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2, 2, 1)
)
ciscoSlbDfpInstanceGroup.setObjects(
      *(("CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValDescription"),
        ("CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValDfpValue"))
)
if mibBuilder.loadTexts:
    ciscoSlbDfpInstanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlbDfpInstanceGroup.setDescription("This group represents the fields that identifies the processor and associated DFP value.")

cslbcSlbDfpScalarsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2, 2, 2)
)
cslbcSlbDfpScalarsGroup.setObjects(
      *(("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionOnsetThreshold"),
        ("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionAbateThreshold"),
        ("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionThresholdType"))
)
if mibBuilder.loadTexts:
    cslbcSlbDfpScalarsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbcSlbDfpScalarsGroup.setDescription("This group represents the set of thresholds against which the DFP value is compared.")


# Notification objects

cslbcSlbDfpCongestionOnset = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 0, 1)
)
cslbcSlbDfpCongestionOnset.setObjects(
      *(("CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValDescription"),
        ("CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValDfpValue"),
        ("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionThresholdType"),
        ("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionOnsetThreshold"))
)
if mibBuilder.loadTexts:
    cslbcSlbDfpCongestionOnset.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbcSlbDfpCongestionOnset.setDescription("The server generates this notification when value of cslbcInstanceDfpValue object drops below the threshold indicated by the cslbcDfpCongestionOnsetThreshold object.")

cslbcSlbDfpCongestionAbate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 0, 2)
)
cslbcSlbDfpCongestionAbate.setObjects(
      *(("CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValDescription"),
        ("CISCO-SLB-DFP-MIB", "cslbcProcessorDfpValDfpValue"),
        ("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionAbateThreshold"),
        ("CISCO-SLB-DFP-MIB", "cslbcDfpCongestionThresholdType"))
)
if mibBuilder.loadTexts:
    cslbcSlbDfpCongestionAbate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbcSlbDfpCongestionAbate.setDescription("The server generates this notification when value of cslbcInstanceDfpValue object rises above the threshold indicated by the cslbcDfpCongestionAbateThreshold object.")


# Notifications groups

cslbcSlbDfpCongestionGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2, 2, 3)
)
cslbcSlbDfpCongestionGroup.setObjects(
      *(("CISCO-SLB-DFP-MIB", "cslbcSlbDfpCongestionOnset"),
        ("CISCO-SLB-DFP-MIB", "cslbcSlbDfpCongestionAbate"))
)
if mibBuilder.loadTexts:
    cslbcSlbDfpCongestionGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbcSlbDfpCongestionGroup.setDescription("This groutp represents the group of notifications on Home Agent.")


# Agent capabilities


# Module compliance

ciscoSlbDfpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 689, 2, 1, 1)
)
ciscoSlbDfpMIBCompliance.setObjects(
      *(("CISCO-SLB-DFP-MIB", "ciscoSlbDfpInstanceGroup"),
        ("CISCO-SLB-DFP-MIB", "cslbcSlbDfpScalarsGroup"),
        ("CISCO-SLB-DFP-MIB", "cslbcSlbDfpCongestionGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbDfpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbDfpMIBCompliance.setDescription("The compliance statement for entities which implement ciscoSlbDfp MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SLB-DFP-MIB",
    **{"CslbcDfpValue": CslbcDfpValue,
       "ciscoSlbDfpMIB": ciscoSlbDfpMIB,
       "ciscoSlbDfpMIBNotifs": ciscoSlbDfpMIBNotifs,
       "cslbcSlbDfpCongestionOnset": cslbcSlbDfpCongestionOnset,
       "cslbcSlbDfpCongestionAbate": cslbcSlbDfpCongestionAbate,
       "ciscoSlbDfpMIBObjects": ciscoSlbDfpMIBObjects,
       "cslbcDfpCongestionOnsetThreshold": cslbcDfpCongestionOnsetThreshold,
       "cslbcDfpCongestionAbateThreshold": cslbcDfpCongestionAbateThreshold,
       "cslbcDfpCongestionThresholdType": cslbcDfpCongestionThresholdType,
       "cslbcProcessorDfpValTable": cslbcProcessorDfpValTable,
       "cslbcProcessorDfpValEntry": cslbcProcessorDfpValEntry,
       "cslbcProcessorDfpValPhysicalIndex": cslbcProcessorDfpValPhysicalIndex,
       "cslbcProcessorDfpValDescription": cslbcProcessorDfpValDescription,
       "cslbcProcessorDfpValDfpValue": cslbcProcessorDfpValDfpValue,
       "ciscoSlbDfpMIBConform": ciscoSlbDfpMIBConform,
       "ciscoSlbDfpMIBCompliances": ciscoSlbDfpMIBCompliances,
       "ciscoSlbDfpMIBCompliance": ciscoSlbDfpMIBCompliance,
       "ciscoSlbDfpMIBGroups": ciscoSlbDfpMIBGroups,
       "ciscoSlbDfpInstanceGroup": ciscoSlbDfpInstanceGroup,
       "cslbcSlbDfpScalarsGroup": cslbcSlbDfpScalarsGroup,
       "cslbcSlbDfpCongestionGroup": cslbcSlbDfpCongestionGroup}
)
