# SNMP MIB module (CISCO-SERVICE-CONTROL-LINK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SERVICE-CONTROL-LINK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:45 2026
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

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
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

ciscoServiceControlLinkMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 631)
)
if mibBuilder.loadTexts:
    ciscoServiceControlLinkMIB.setRevisions(
        ("2007-06-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoServiceControlLinkMIB.setLastUpdated("200706260000Z")
if mibBuilder.loadTexts:
    ciscoServiceControlLinkMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoServiceControlLinkMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-excelsior-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoServiceControlLinkMIB.setDescription("This MIB module provides information about the status and configuration of links used by service control entities. The link on a service control entity is a contained entity that joins subscriber side port(s) to network side port(s).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CsceLinkModeType(TextualConvention, Integer32):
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
        description = "An enumerated value which identifies the various modes of a link. 'other' None of the following. 'bypass' The traffic is forwarded from one port to the other using an internal splitter. 'forwarding' The traffic is forwarded through the internal hardware and software modules of the system. 'cutoff' The traffic is dropped by the system. 'sniffing' The traffic is passed in the same manner as in 'bypass' mode, however a copy of the traffic is made and analyzed internally in the box."


# MIB Managed Objects in the order of their OIDs

_CiscoSCLinkMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSCLinkMIBNotifs = _CiscoSCLinkMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 0)
)
_CiscoSCLinkMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSCLinkMIBObjects = _CiscoSCLinkMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1)
)
_CscLinkNotifsEnabled_Type = TruthValue
_CscLinkNotifsEnabled_Object = MibScalar
cscLinkNotifsEnabled = _CscLinkNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 1),
    _CscLinkNotifsEnabled_Type()
)
cscLinkNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscLinkNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkNotifsEnabled.setDescription("This object controls whether the cServiceLinkModeChange notification is generated. A 'false' value will prevent notifications from being generated.")
_CscLinkStatusTable_Object = MibTable
cscLinkStatusTable = _CscLinkStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2)
)
if mibBuilder.loadTexts:
    cscLinkStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkStatusTable.setDescription("This table provides information regarding the configuration and status of the links that pass through the service control entity and carry inband traffic. The link is an entity and has an entry in the entPhysicalTable of the ENTITY-MIB with entPhysicalClass of 'other' and is contained in entity 'chassis' or 'module'. A link entity contains entities from the entPhysicalTable of entPhysicalClass 'port'. The number of entries in this table is determined by the number of service control entities in the entPhysicalTable and the number of links supported by each. Each Link entity contains at least a subscriber side port entity and a network side port entity.")
_CscLinkStatusEntry_Object = MibTableRow
cscLinkStatusEntry = _CscLinkStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1)
)
cscLinkStatusEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cscLinkStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkStatusEntry.setDescription("An entry (conceptual row) in the cscLinkStatusTable created by the agent for every link entity contained in the service control entity after initilization. entPhysicalIndex is index for this table which represents entities of 'other' entPhysicalClass.")
_CscLinkAdminModeOnActive_Type = CsceLinkModeType
_CscLinkAdminModeOnActive_Object = MibTableColumn
cscLinkAdminModeOnActive = _CscLinkAdminModeOnActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 1),
    _CscLinkAdminModeOnActive_Type()
)
cscLinkAdminModeOnActive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscLinkAdminModeOnActive.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkAdminModeOnActive.setDescription("This object indicates the desired mode of the link when the entity that contains this link has the operating status of active and the entity is not in boot or failure state.")
_CscLinkAdminModeOnFailure_Type = CsceLinkModeType
_CscLinkAdminModeOnFailure_Object = MibTableColumn
cscLinkAdminModeOnFailure = _CscLinkAdminModeOnFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 2),
    _CscLinkAdminModeOnFailure_Type()
)
cscLinkAdminModeOnFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscLinkAdminModeOnFailure.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkAdminModeOnFailure.setDescription("This object indicates the desired mode of the link when the entity that contains this link has the operational status of failure.")
_CscLinkOperMode_Type = CsceLinkModeType
_CscLinkOperMode_Object = MibTableColumn
cscLinkOperMode = _CscLinkOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 3),
    _CscLinkOperMode_Type()
)
cscLinkOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscLinkOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkOperMode.setDescription("This object reflects the operational mode of the link.")


class _CscLinkAdminReflectionEnable_Type(Integer32):
    """Custom type cscLinkAdminReflectionEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("reflectionEnabled", 1),
          ("reflectionOnAllPortsEnabled", 2),
          ("reflectionDisabled", 3))
    )


_CscLinkAdminReflectionEnable_Type.__name__ = "Integer32"
_CscLinkAdminReflectionEnable_Object = MibTableColumn
cscLinkAdminReflectionEnable = _CscLinkAdminReflectionEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 4),
    _CscLinkAdminReflectionEnable_Type()
)
cscLinkAdminReflectionEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscLinkAdminReflectionEnable.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkAdminReflectionEnable.setDescription("This object indicates how the failure status of the physical link on one port should be reflected to the other port(s) of the link. 'reflectionEnabled' : Failure is reflected on the other port of the link. 'reflectionOnAllPortsEnabled': Failure of Physical Link is reflected on all other ports on all links. 'reflectionDisabled' : Port status is not reflected on the link.")
_CscLinkSubscriberSidePortIndex_Type = EntPhysicalIndexOrZero
_CscLinkSubscriberSidePortIndex_Object = MibTableColumn
cscLinkSubscriberSidePortIndex = _CscLinkSubscriberSidePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 5),
    _CscLinkSubscriberSidePortIndex_Type()
)
cscLinkSubscriberSidePortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscLinkSubscriberSidePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkSubscriberSidePortIndex.setDescription("This object specifies the entPhysicalIndex value that uniquely identifies the port entity contained in this link entity in the entPhysicalTable. This port entity is connected to the subscriber side.")
_CscLinkNetworkSidePortIndex_Type = EntPhysicalIndexOrZero
_CscLinkNetworkSidePortIndex_Object = MibTableColumn
cscLinkNetworkSidePortIndex = _CscLinkNetworkSidePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 6),
    _CscLinkNetworkSidePortIndex_Type()
)
cscLinkNetworkSidePortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscLinkNetworkSidePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkNetworkSidePortIndex.setDescription("This object specifies the entPhysicalIndex value that uniquely identifies the port entity contained in this link entity in the entPhysicalTable. This port entity is connected to the network side.")


class _CscLinkAdminReflectionState_Type(Integer32):
    """Custom type cscLinkAdminReflectionState based on Integer32"""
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
        *(("noLinkReflection", 1),
          ("reflectingFailureToNetwork", 2),
          ("reflectingFailureToSubscriber", 3),
          ("reflectingFailureToBoth", 4))
    )


_CscLinkAdminReflectionState_Type.__name__ = "Integer32"
_CscLinkAdminReflectionState_Object = MibTableColumn
cscLinkAdminReflectionState = _CscLinkAdminReflectionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 1, 2, 1, 7),
    _CscLinkAdminReflectionState_Type()
)
cscLinkAdminReflectionState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscLinkAdminReflectionState.setStatus("current")
if mibBuilder.loadTexts:
    cscLinkAdminReflectionState.setDescription("This object indicates how the link propagates the failure state between the ports on each end of the link. 'noLinkReflection' : No failure is currently being reflected. 'reflectingFailureToNetwork' : Link failure on subscriber side is reflected to the network side. 'reflectingFailureToSubscriber': Link failure on network side is reflected to the subscriber side. 'reflectingFailureToBoth' : Failure reflected to both sides of the link.")
_CiscoSCLinkMIBConform_ObjectIdentity = ObjectIdentity
ciscoSCLinkMIBConform = _CiscoSCLinkMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2)
)
_CiscoSCLinkMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSCLinkMIBCompliances = _CiscoSCLinkMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2, 1)
)
_CiscoSCLinkMIBObjectGroups_ObjectIdentity = ObjectIdentity
ciscoSCLinkMIBObjectGroups = _CiscoSCLinkMIBObjectGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2, 2)
)

# Managed Objects groups

cSCLinkMIBObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2, 2, 1)
)
cSCLinkMIBObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkAdminModeOnActive"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkAdminModeOnFailure"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkOperMode"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkAdminReflectionEnable"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkSubscriberSidePortIndex"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkNetworkSidePortIndex"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkAdminReflectionState"))
)
if mibBuilder.loadTexts:
    cSCLinkMIBObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSCLinkMIBObjectGroup.setDescription("Collection of objects for link status.")

cSCLinkNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2, 2, 3)
)
cSCLinkNotifControlGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkNotifsEnabled")
)
if mibBuilder.loadTexts:
    cSCLinkNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSCLinkNotifControlGroup.setDescription("This is a collection of objects that controls the enable/disable of notifications defined in this MIB.")


# Notification objects

ciscoServiceControlLinkModeChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 0, 1)
)
ciscoServiceControlLinkModeChange.setObjects(
    ("CISCO-SERVICE-CONTROL-LINK-MIB", "cscLinkOperMode")
)
if mibBuilder.loadTexts:
    ciscoServiceControlLinkModeChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoServiceControlLinkModeChange.setDescription("This notification signifies that the agent entity has detected that the cscLinkOperMode object in this MIB has changed.")


# Notifications groups

cSCLinkMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2, 2, 2)
)
cSCLinkMIBNotificationGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-LINK-MIB", "ciscoServiceControlLinkModeChange")
)
if mibBuilder.loadTexts:
    cSCLinkMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSCLinkMIBNotificationGroup.setDescription("This group contains notifications of this MIB.")


# Agent capabilities


# Module compliance

cServiceLinkMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 631, 2, 1, 1)
)
cServiceLinkMIBCompliance.setObjects(
      *(("CISCO-SERVICE-CONTROL-LINK-MIB", "cSCLinkMIBObjectGroup"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cSCLinkMIBNotificationGroup"),
        ("CISCO-SERVICE-CONTROL-LINK-MIB", "cSCLinkNotifControlGroup"))
)
if mibBuilder.loadTexts:
    cServiceLinkMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cServiceLinkMIBCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SERVICE-CONTROL-LINK-MIB",
    **{"CsceLinkModeType": CsceLinkModeType,
       "ciscoServiceControlLinkMIB": ciscoServiceControlLinkMIB,
       "ciscoSCLinkMIBNotifs": ciscoSCLinkMIBNotifs,
       "ciscoServiceControlLinkModeChange": ciscoServiceControlLinkModeChange,
       "ciscoSCLinkMIBObjects": ciscoSCLinkMIBObjects,
       "cscLinkNotifsEnabled": cscLinkNotifsEnabled,
       "cscLinkStatusTable": cscLinkStatusTable,
       "cscLinkStatusEntry": cscLinkStatusEntry,
       "cscLinkAdminModeOnActive": cscLinkAdminModeOnActive,
       "cscLinkAdminModeOnFailure": cscLinkAdminModeOnFailure,
       "cscLinkOperMode": cscLinkOperMode,
       "cscLinkAdminReflectionEnable": cscLinkAdminReflectionEnable,
       "cscLinkSubscriberSidePortIndex": cscLinkSubscriberSidePortIndex,
       "cscLinkNetworkSidePortIndex": cscLinkNetworkSidePortIndex,
       "cscLinkAdminReflectionState": cscLinkAdminReflectionState,
       "ciscoSCLinkMIBConform": ciscoSCLinkMIBConform,
       "ciscoSCLinkMIBCompliances": ciscoSCLinkMIBCompliances,
       "cServiceLinkMIBCompliance": cServiceLinkMIBCompliance,
       "ciscoSCLinkMIBObjectGroups": ciscoSCLinkMIBObjectGroups,
       "cSCLinkMIBObjectGroup": cSCLinkMIBObjectGroup,
       "cSCLinkMIBNotificationGroup": cSCLinkMIBNotificationGroup,
       "cSCLinkNotifControlGroup": cSCLinkNotifControlGroup}
)
