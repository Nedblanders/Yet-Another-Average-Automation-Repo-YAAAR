# SNMP MIB module (CISCO-DLR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DLR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:07 2026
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

ciscoDlrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 865)
)
if mibBuilder.loadTexts:
    ciscoDlrMIB.setRevisions(
        ("2019-09-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDlrMIB.setLastUpdated("201909110000Z")
if mibBuilder.loadTexts:
    ciscoDlrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDlrMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-<list>@cisco.com")
if mibBuilder.loadTexts:
    ciscoDlrMIB.setDescription("The CISCO-DLR-MIB is used to monitor the Device Level Ring (DLR) and notifying their state change. The Device Level Ring Protocol (DLR) is a redundancy protocol for EtherNet/IP and operates on OSI Layer 2. It can detect bus faults in a single line topology compensated by activating a redundant communication path. Thus DLR allows to build fast recovering and redundant network topologies that do not influence the controlling applications")


# Types definitions


# TEXTUAL-CONVENTIONS



class DlrNetworkStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 0),
          ("ringNormal", 1),
          ("ringFault", 2),
          ("ringUnexcpectedLoop", 3),
          ("ringPartialFault", 4),
          ("ringRapidFaultRestore", 5))
    )

    if mibBuilder.loadTexts:
        description = "Operational status of the DLR ring. undefined(0) Value is not valid. ringNormal(1) DLR ring is in normal state. ringFault(2) DLR ring is in fault state. ringUnexcpectedLoop(3) DLR ring is in unexpected loop. ringPartialFault(4) DLR ring is in partial fault state. ringRapidFaultRestore(5) DLR ring is in rapid fault restore cycle state."
    if mibBuilder.loadTexts:
        reference = "Dlr ring network status"


class DlrDeviceState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 0),
          ("supBackup", 1),
          ("supActive", 2),
          ("normalRing", 3),
          ("nonDlr", 4))
    )

    if mibBuilder.loadTexts:
        description = "Operational status of the DLR Device. undefined(0) Value is not valid. supBackup(1) DLR device is in Supervisor backup state. supActive(2) DLR device is in Supervisor active state. normalRing(3) DLR device is a normal ring device. nonDlr(4) Device is a non DLR device."
    if mibBuilder.loadTexts:
        reference = "Dlr ring device status"


class DlrGatewayDeviceStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 0),
          ("nonGateway", 1),
          ("activeGateway", 2),
          ("backupGateway", 3),
          ("faultGateway", 4),
          ("nonSupportedGateway", 5),
          ("partialFaultGateway", 6))
    )

    if mibBuilder.loadTexts:
        description = "Operational status of the DLR ring. undefined(0) Value is not valid. nonGateway(1) Not a Gateway device. activeGateway(2) Device is a active gateway. backupGateway(3) Device is a backup gateway. faultGateway(4) Device is an fault gateway state. nonSupportedGateway(5) Device donot support gateway. partialFaultGateway(6) Device is a partial fault gateway."
    if mibBuilder.loadTexts:
        reference = "Dlr ring gateway device status"


class DlrGatewayDeviceState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 0),
          ("gatewayIdle", 1),
          ("activeListen", 2),
          ("activeNormal", 3),
          ("fault", 4),
          ("backupNormal", 5),
          ("lossUplink", 6),
          ("partialNetworkfault", 7))
    )

    if mibBuilder.loadTexts:
        description = "Operational status of the DLR Device. undefined(0) Value is not valid. gatewayIdle(1) DLR gateway device is in idle state. activeListen(2) DLR gateway device is in active listen state. activeNormal(3) DLR gateway device is in active normal state. fault(4) DLR gateway device is in fault state. backupNormal(5) DLR gateway device is in backup normal state. lossUplink(6) DLR gateway device is lost up link. partialNetworkfault(7) DLR gateway device partial network fault state"
    if mibBuilder.loadTexts:
        reference = "Dlr ring gateway device state"


# MIB Managed Objects in the order of their OIDs

_CiscoDlrMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDlrMIBNotifs = _CiscoDlrMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 0)
)
_CiscoDlrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDlrMIBObjects = _CiscoDlrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1)
)
_CiscoDlrRingTable_Object = MibTable
ciscoDlrRingTable = _CiscoDlrRingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoDlrRingTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingTable.setDescription("This table contains one row per each Device Level redundancy ring configured on the device.")
_CiscoDlrRingEntry_Object = MibTableRow
ciscoDlrRingEntry = _CiscoDlrRingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1)
)
ciscoDlrRingEntry.setIndexNames(
    (0, "CISCO-DLR-MIB", "ciscoDlrRingIndex"),
)
if mibBuilder.loadTexts:
    ciscoDlrRingEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingEntry.setDescription("Information about a particular DLR ring entry.Each entry provides objects (ciscoDlrRingId, ciscoDlrDomainName , ciscoDlrRingNetworkStatus, ciscoDlrRingDeviceState, ciscoDlrRingGatewayDeviceStatus and ciscoDlrRingGatewayDevicetate) to help an NMS identify and characterize the entry and objects.")
_CiscoDlrRingIndex_Type = Unsigned32
_CiscoDlrRingIndex_Object = MibTableColumn
ciscoDlrRingIndex = _CiscoDlrRingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 1),
    _CiscoDlrRingIndex_Type()
)
ciscoDlrRingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoDlrRingIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingIndex.setDescription("The index of the entry")
_CiscoDlrRingID_Type = Unsigned32
_CiscoDlrRingID_Object = MibTableColumn
ciscoDlrRingID = _CiscoDlrRingID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 2),
    _CiscoDlrRingID_Type()
)
ciscoDlrRingID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoDlrRingID.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingID.setDescription("A ring identifier of a DLR ring.")
_CiscoDlrRingName_Type = DisplayString
_CiscoDlrRingName_Object = MibTableColumn
ciscoDlrRingName = _CiscoDlrRingName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 3),
    _CiscoDlrRingName_Type()
)
ciscoDlrRingName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoDlrRingName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingName.setDescription("A textual description of DLR ring. This object should contain a string which identifies the dlr ring name.")
_CiscoDlrRingNetworkStatus_Type = DlrNetworkStatus
_CiscoDlrRingNetworkStatus_Object = MibTableColumn
ciscoDlrRingNetworkStatus = _CiscoDlrRingNetworkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 4),
    _CiscoDlrRingNetworkStatus_Type()
)
ciscoDlrRingNetworkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoDlrRingNetworkStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingNetworkStatus.setDescription("Operational status of the DLR network. The different opertions status of are defined as part of DlrNetworkStatus.")
_CiscoDlrRingDeviceState_Type = DlrDeviceState
_CiscoDlrRingDeviceState_Object = MibTableColumn
ciscoDlrRingDeviceState = _CiscoDlrRingDeviceState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 5),
    _CiscoDlrRingDeviceState_Type()
)
ciscoDlrRingDeviceState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoDlrRingDeviceState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingDeviceState.setDescription("Operational status of the DLR Device. The different opertional state of the device is defined as part of DlrDeviceState.")
_CiscoDlrRingGatewayDeviceStatus_Type = DlrGatewayDeviceStatus
_CiscoDlrRingGatewayDeviceStatus_Object = MibTableColumn
ciscoDlrRingGatewayDeviceStatus = _CiscoDlrRingGatewayDeviceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 6),
    _CiscoDlrRingGatewayDeviceStatus_Type()
)
ciscoDlrRingGatewayDeviceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoDlrRingGatewayDeviceStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingGatewayDeviceStatus.setDescription("Operational status of the DLR Gateway Device. The different operational staus of the gateway device are defined as part of DlrGatewayStatus.")
_CiscoDlrRingGatewayDeviceState_Type = DlrGatewayDeviceState
_CiscoDlrRingGatewayDeviceState_Object = MibTableColumn
ciscoDlrRingGatewayDeviceState = _CiscoDlrRingGatewayDeviceState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 1, 1, 1, 7),
    _CiscoDlrRingGatewayDeviceState_Type()
)
ciscoDlrRingGatewayDeviceState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoDlrRingGatewayDeviceState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrRingGatewayDeviceState.setDescription("Operational state of the DLR Gateway Device. The different opertional state are defined as part of DlrGatewayState.")
_CiscoDlrMIBConform_ObjectIdentity = ObjectIdentity
ciscoDlrMIBConform = _CiscoDlrMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 2)
)
_CiscoDlrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDlrMIBCompliances = _CiscoDlrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 2, 1)
)
_CiscoDlrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDlrMIBGroups = _CiscoDlrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 2, 2)
)

# Managed Objects groups

ciscoDlrMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 2, 2, 1)
)
ciscoDlrMIBMainObjectGroup.setObjects(
      *(("CISCO-DLR-MIB", "ciscoDlrRingID"),
        ("CISCO-DLR-MIB", "ciscoDlrRingNetworkStatus"),
        ("CISCO-DLR-MIB", "ciscoDlrRingDeviceState"),
        ("CISCO-DLR-MIB", "ciscoDlrRingGatewayDeviceStatus"),
        ("CISCO-DLR-MIB", "ciscoDlrRingGatewayDeviceState"),
        ("CISCO-DLR-MIB", "ciscoDlrRingName"))
)
if mibBuilder.loadTexts:
    ciscoDlrMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDlrMIBMainObjectGroup.setDescription("A collection of objects required for monitoring of DLR ring.")


# Notification objects

ciscoDlrRingStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 0, 1)
)
ciscoDlrRingStatus.setObjects(
      *(("CISCO-DLR-MIB", "ciscoDlrRingID"),
        ("CISCO-DLR-MIB", "ciscoDlrRingName"),
        ("CISCO-DLR-MIB", "ciscoDlrRingNetworkStatus"))
)
if mibBuilder.loadTexts:
    ciscoDlrRingStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDlrRingStatus.setDescription("A ciscoDlrRingSatus notification is generated when the value of ciscoDlrRingNetworkStatus is changed to Normal or Fault. The notification contains information of ciscoDlrRingID, ciscoDlrRingName, ciscoDlrNetworkStatus.")

ciscoDlrRingSupervisorStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 0, 2)
)
ciscoDlrRingSupervisorStatus.setObjects(
      *(("CISCO-DLR-MIB", "ciscoDlrRingID"),
        ("CISCO-DLR-MIB", "ciscoDlrRingName"),
        ("CISCO-DLR-MIB", "ciscoDlrRingDeviceState"))
)
if mibBuilder.loadTexts:
    ciscoDlrRingSupervisorStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDlrRingSupervisorStatus.setDescription("A ciscoDlrRingSupervisorSatus notification is generated when the value of ciscoDlrRingDeviceState is changed to ACTIVE or BACKUP. The notification contains ciscoDlrRingID, ciscoDlrRingName, ciscoDlrDeviceStatus.")

ciscoDlrRingGatewayStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 0, 3)
)
ciscoDlrRingGatewayStatus.setObjects(
      *(("CISCO-DLR-MIB", "ciscoDlrRingID"),
        ("CISCO-DLR-MIB", "ciscoDlrRingName"),
        ("CISCO-DLR-MIB", "ciscoDlrRingGatewayDeviceStatus"))
)
if mibBuilder.loadTexts:
    ciscoDlrRingGatewayStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDlrRingGatewayStatus.setDescription("A ciscoDlrRingGatewaySatus notification is generated when the value of ciscoDlrRingGatewayDeviceState is changed to ACTIVE or BACKUP. The notification contains ciscoDlrRingID, ciscoDlrRingName, ciscoDlrGatewayDeviceStatus.")


# Notifications groups

ciscoDlrMIBNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 2, 2, 2)
)
ciscoDlrMIBNotifyGroup.setObjects(
      *(("CISCO-DLR-MIB", "ciscoDlrRingStatus"),
        ("CISCO-DLR-MIB", "ciscoDlrRingSupervisorStatus"),
        ("CISCO-DLR-MIB", "ciscoDlrRingGatewayStatus"))
)
if mibBuilder.loadTexts:
    ciscoDlrMIBNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDlrMIBNotifyGroup.setDescription("Collection of notification which indicates diffferent state changes of DLR ring, Supervisor Device, Gateway device.")


# Agent capabilities


# Module compliance

ciscoDlrMIBModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 865, 2, 1, 1)
)
ciscoDlrMIBModuleCompliance.setObjects(
      *(("CISCO-DLR-MIB", "ciscoDlrMIBMainObjectGroup"),
        ("CISCO-DLR-MIB", "ciscoDlrMIBNotifyGroup"))
)
if mibBuilder.loadTexts:
    ciscoDlrMIBModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDlrMIBModuleCompliance.setDescription("This includes all the mandatory groups required for DLR mib")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DLR-MIB",
    **{"DlrNetworkStatus": DlrNetworkStatus,
       "DlrDeviceState": DlrDeviceState,
       "DlrGatewayDeviceStatus": DlrGatewayDeviceStatus,
       "DlrGatewayDeviceState": DlrGatewayDeviceState,
       "ciscoDlrMIB": ciscoDlrMIB,
       "ciscoDlrMIBNotifs": ciscoDlrMIBNotifs,
       "ciscoDlrRingStatus": ciscoDlrRingStatus,
       "ciscoDlrRingSupervisorStatus": ciscoDlrRingSupervisorStatus,
       "ciscoDlrRingGatewayStatus": ciscoDlrRingGatewayStatus,
       "ciscoDlrMIBObjects": ciscoDlrMIBObjects,
       "ciscoDlrRingTable": ciscoDlrRingTable,
       "ciscoDlrRingEntry": ciscoDlrRingEntry,
       "ciscoDlrRingIndex": ciscoDlrRingIndex,
       "ciscoDlrRingID": ciscoDlrRingID,
       "ciscoDlrRingName": ciscoDlrRingName,
       "ciscoDlrRingNetworkStatus": ciscoDlrRingNetworkStatus,
       "ciscoDlrRingDeviceState": ciscoDlrRingDeviceState,
       "ciscoDlrRingGatewayDeviceStatus": ciscoDlrRingGatewayDeviceStatus,
       "ciscoDlrRingGatewayDeviceState": ciscoDlrRingGatewayDeviceState,
       "ciscoDlrMIBConform": ciscoDlrMIBConform,
       "ciscoDlrMIBCompliances": ciscoDlrMIBCompliances,
       "ciscoDlrMIBModuleCompliance": ciscoDlrMIBModuleCompliance,
       "ciscoDlrMIBGroups": ciscoDlrMIBGroups,
       "ciscoDlrMIBMainObjectGroup": ciscoDlrMIBMainObjectGroup,
       "ciscoDlrMIBNotifyGroup": ciscoDlrMIBNotifyGroup}
)
