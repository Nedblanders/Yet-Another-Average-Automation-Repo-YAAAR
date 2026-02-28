# SNMP MIB module (CISCO-AAA-SESSION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AAA-SESSION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:06 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 RowPointer,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAAASessionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150)
)
if mibBuilder.loadTexts:
    ciscoAAASessionMIB.setRevisions(
        ("2006-03-21 00:00",
         "2002-04-11 00:00",
         "1999-11-16 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAAASessionMIB.setLastUpdated("200603210000Z")
if mibBuilder.loadTexts:
    ciscoAAASessionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAAASessionMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoAAASessionMIB.setDescription("This MIB module provides data for accounting sessions based on Authentication, Authorization, Accounting (AAA) protocols. References: RFC 2139 RADIUS Accounting The TACACS+ Protocol Version 1.78, Internet Draft ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CctCallId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Represents a Call Identifier. The call identifier is used as an unique identifier for an call within the system. A zero value indicates no call ID. "


class CasnSessionId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "Represents an Accounting Session Identifier. The session identifier is used as an unique identifier for a session within the system. "


# MIB Managed Objects in the order of their OIDs

_CasnMIBObjects_ObjectIdentity = ObjectIdentity
casnMIBObjects = _CasnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1)
)
_CasnActive_ObjectIdentity = ObjectIdentity
casnActive = _CasnActive_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1)
)
_CasnActiveTableEntries_Type = Gauge32
_CasnActiveTableEntries_Object = MibScalar
casnActiveTableEntries = _CasnActiveTableEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 1),
    _CasnActiveTableEntries_Type()
)
casnActiveTableEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnActiveTableEntries.setStatus("current")
if mibBuilder.loadTexts:
    casnActiveTableEntries.setDescription("Number of entries currently in casnActiveTable ")
_CasnActiveTableHighWaterMark_Type = Gauge32
_CasnActiveTableHighWaterMark_Object = MibScalar
casnActiveTableHighWaterMark = _CasnActiveTableHighWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 2),
    _CasnActiveTableHighWaterMark_Type()
)
casnActiveTableHighWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnActiveTableHighWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    casnActiveTableHighWaterMark.setDescription("Maximum number of entries present in casnActiveTable since last system re-initialization. This corresponds to the maximum value reported by casnActiveTableEntries. ")
_CasnActiveTable_Object = MibTable
casnActiveTable = _CasnActiveTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3)
)
if mibBuilder.loadTexts:
    casnActiveTable.setStatus("current")
if mibBuilder.loadTexts:
    casnActiveTable.setDescription("This table contains entries for active AAA accounting sessions in the system. ")
_CasnActiveEntry_Object = MibTableRow
casnActiveEntry = _CasnActiveEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1)
)
casnActiveEntry.setIndexNames(
    (0, "CISCO-AAA-SESSION-MIB", "casnSessionId"),
)
if mibBuilder.loadTexts:
    casnActiveEntry.setStatus("current")
if mibBuilder.loadTexts:
    casnActiveEntry.setDescription("The information regarding a single accounting session. Entries are created when a new accounting session is begun. Entries are removed when the accounting session is ended. Initiating termination of a session with the object casnDisconnect will cause removal of the entry when the session completes termination. ")
_CasnSessionId_Type = CasnSessionId
_CasnSessionId_Object = MibTableColumn
casnSessionId = _CasnSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 1),
    _CasnSessionId_Type()
)
casnSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    casnSessionId.setStatus("current")
if mibBuilder.loadTexts:
    casnSessionId.setDescription("This is the session identification used by the accounting protocol. This value is unique to a session within the system, even if multiple accounting protocols are in use. The value of this object corresponds to these accounting protocol attributes. RADIUS: attribute 44, Acct-Session-Id TACACS+: attribute 'task_id' ")


class _CasnUserId_Type(DisplayString):
    """Custom type casnUserId based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CasnUserId_Type.__name__ = "DisplayString"
_CasnUserId_Object = MibTableColumn
casnUserId = _CasnUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 2),
    _CasnUserId_Type()
)
casnUserId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnUserId.setStatus("current")
if mibBuilder.loadTexts:
    casnUserId.setDescription("The User login ID or zero length string if unavailable. The value of this object corresponds to these accounting protocol attributes. RADIUS: attribute 1, User-Name TACACS+: attribute 'user' ")
_CasnIpAddr_Type = IpAddress
_CasnIpAddr_Object = MibTableColumn
casnIpAddr = _CasnIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 3),
    _CasnIpAddr_Type()
)
casnIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    casnIpAddr.setDescription("The IP address of the session or 0.0.0.0 if not applicable or unavailable. RADIUS: attribute 8, Framed-IP-Address TACACS+: attribute 'addr' ")
_CasnIdleTime_Type = Gauge32
_CasnIdleTime_Object = MibTableColumn
casnIdleTime = _CasnIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 4),
    _CasnIdleTime_Type()
)
casnIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    casnIdleTime.setUnits("seconds")
if mibBuilder.loadTexts:
    casnIdleTime.setDescription("The elapsed time that this session has been idle. This is the time since the last user-level data has been received or transmitted. Protocol level handshaking associated with the call is considered to be idle for this object. ")
_CasnDisconnect_Type = TruthValue
_CasnDisconnect_Object = MibTableColumn
casnDisconnect = _CasnDisconnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 5),
    _CasnDisconnect_Type()
)
casnDisconnect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    casnDisconnect.setStatus("current")
if mibBuilder.loadTexts:
    casnDisconnect.setDescription("This object is used to terminate this session. Setting the value to true(1) will initiate termination of this session. The entry will be removed once the session has completed termination. Once this object has been set to true(1), the session termination process can not be cancelled by setting the value false(2). ")
_CasnCallTrackerId_Type = CctCallId
_CasnCallTrackerId_Object = MibTableColumn
casnCallTrackerId = _CasnCallTrackerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 6),
    _CasnCallTrackerId_Type()
)
casnCallTrackerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnCallTrackerId.setStatus("current")
if mibBuilder.loadTexts:
    casnCallTrackerId.setDescription("The value of this object is the entry index in the CISCO-CALL-TRACKER-MIB cctActiveTable of the call corresponding to this accounting session. Using the value of this object to query the cctActiveTable will provide more detailed data regarding the session represented by this casnActiveEntry. ")
_CasnNasPort_Type = RowPointer
_CasnNasPort_Object = MibTableColumn
casnNasPort = _CasnNasPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 7),
    _CasnNasPort_Type()
)
casnNasPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnNasPort.setStatus("current")
if mibBuilder.loadTexts:
    casnNasPort.setDescription("The value of this object identifies a particular conceptual row associated with the session identified by casnSessionId. The conceptual row that this object points to represents a port that is used to transport a session. If the port transporting the session cannot be determined, the value of this object will be zeroDotZero. For example, suppose a session is established using an ATM PVC. If the ifIndex of the ATM interface is 7, and the VPI/VCI values of the PVC are 1, 100 respectively, then the value of this object might be as follows: casnNasPort.15 = atmVclAdminStatus.7.1.100 ^ ^ ^ ^ | | | | casnSessionId --+ | | | ifIndex -------------------------+ | | atmVclVpi ---------------------------+ | atmVclVci ------------------------------+ where atmVclAdminStatus is the first accessible object of the atmVclTable of the ATM-MIB. ")
_CasnVaiIfIndex_Type = InterfaceIndexOrZero
_CasnVaiIfIndex_Object = MibTableColumn
casnVaiIfIndex = _CasnVaiIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 1, 3, 1, 8),
    _CasnVaiIfIndex_Type()
)
casnVaiIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnVaiIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    casnVaiIfIndex.setDescription("The ifIndex of the Virtual Access Interface (VAI) that is associated with the PPP session. This interface may not be represented in the IF-MIB in which case the value of this object will be zero. ")
_CasnGeneral_ObjectIdentity = ObjectIdentity
casnGeneral = _CasnGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 2)
)
_CasnTotalSessions_Type = Counter32
_CasnTotalSessions_Object = MibScalar
casnTotalSessions = _CasnTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 2, 1),
    _CasnTotalSessions_Type()
)
casnTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    casnTotalSessions.setDescription("Total number of sessions since last system re-initialization. This value includes all sessions currently in the casnActiveTable and all previous sessions whether terminated via casnDisconnect or via other mechanisms. ")
_CasnDisconnectedSessions_Type = Counter32
_CasnDisconnectedSessions_Object = MibScalar
casnDisconnectedSessions = _CasnDisconnectedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 1, 2, 2),
    _CasnDisconnectedSessions_Type()
)
casnDisconnectedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    casnDisconnectedSessions.setStatus("current")
if mibBuilder.loadTexts:
    casnDisconnectedSessions.setDescription("Total number of sessions which have been disconnected using casnDisconnect since last system re-initialization. This value includes any sessions still in the casnActiveTable with a casnDisconnect value of true(1) and all previous sessions which terminated as a result of setting casnDisconnect. ")
_CasnMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
casnMIBNotificationPrefix = _CasnMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 2)
)
_CasnMIBNotifications_ObjectIdentity = ObjectIdentity
casnMIBNotifications = _CasnMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 2, 1)
)
_CasnMIBConformance_ObjectIdentity = ObjectIdentity
casnMIBConformance = _CasnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3)
)
_CasnMIBCompliances_ObjectIdentity = ObjectIdentity
casnMIBCompliances = _CasnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 1)
)
_CasnMIBGroups_ObjectIdentity = ObjectIdentity
casnMIBGroups = _CasnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 2)
)

# Managed Objects groups

casnActiveGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 2, 1)
)
casnActiveGroup.setObjects(
      *(("CISCO-AAA-SESSION-MIB", "casnActiveTableEntries"),
        ("CISCO-AAA-SESSION-MIB", "casnActiveTableHighWaterMark"),
        ("CISCO-AAA-SESSION-MIB", "casnUserId"),
        ("CISCO-AAA-SESSION-MIB", "casnIpAddr"),
        ("CISCO-AAA-SESSION-MIB", "casnIdleTime"),
        ("CISCO-AAA-SESSION-MIB", "casnDisconnect"),
        ("CISCO-AAA-SESSION-MIB", "casnCallTrackerId"))
)
if mibBuilder.loadTexts:
    casnActiveGroup.setStatus("current")
if mibBuilder.loadTexts:
    casnActiveGroup.setDescription("A collection of objects providing the AAA session information. ")

casnGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 2, 2)
)
casnGeneralGroup.setObjects(
      *(("CISCO-AAA-SESSION-MIB", "casnTotalSessions"),
        ("CISCO-AAA-SESSION-MIB", "casnDisconnectedSessions"))
)
if mibBuilder.loadTexts:
    casnGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    casnGeneralGroup.setDescription("A collection of objects providing the AAA session information. ")

casnActiveGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 2, 3)
)
casnActiveGroupSup1.setObjects(
      *(("CISCO-AAA-SESSION-MIB", "casnNasPort"),
        ("CISCO-AAA-SESSION-MIB", "casnVaiIfIndex"))
)
if mibBuilder.loadTexts:
    casnActiveGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    casnActiveGroupSup1.setDescription("A collection of objects that supplements the casnActiveGroup. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

casnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 1, 1)
)
casnMIBCompliance.setObjects(
      *(("CISCO-AAA-SESSION-MIB", "casnActiveGroup"),
        ("CISCO-AAA-SESSION-MIB", "casnGeneralGroup"))
)
if mibBuilder.loadTexts:
    casnMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    casnMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO AAA Session MIB")

casnMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 150, 3, 1, 2)
)
casnMIBComplianceRev1.setObjects(
      *(("CISCO-AAA-SESSION-MIB", "casnActiveGroup"),
        ("CISCO-AAA-SESSION-MIB", "casnGeneralGroup"),
        ("CISCO-AAA-SESSION-MIB", "casnActiveGroupSup1"))
)
if mibBuilder.loadTexts:
    casnMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    casnMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO AAA Session MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AAA-SESSION-MIB",
    **{"CctCallId": CctCallId,
       "CasnSessionId": CasnSessionId,
       "ciscoAAASessionMIB": ciscoAAASessionMIB,
       "casnMIBObjects": casnMIBObjects,
       "casnActive": casnActive,
       "casnActiveTableEntries": casnActiveTableEntries,
       "casnActiveTableHighWaterMark": casnActiveTableHighWaterMark,
       "casnActiveTable": casnActiveTable,
       "casnActiveEntry": casnActiveEntry,
       "casnSessionId": casnSessionId,
       "casnUserId": casnUserId,
       "casnIpAddr": casnIpAddr,
       "casnIdleTime": casnIdleTime,
       "casnDisconnect": casnDisconnect,
       "casnCallTrackerId": casnCallTrackerId,
       "casnNasPort": casnNasPort,
       "casnVaiIfIndex": casnVaiIfIndex,
       "casnGeneral": casnGeneral,
       "casnTotalSessions": casnTotalSessions,
       "casnDisconnectedSessions": casnDisconnectedSessions,
       "casnMIBNotificationPrefix": casnMIBNotificationPrefix,
       "casnMIBNotifications": casnMIBNotifications,
       "casnMIBConformance": casnMIBConformance,
       "casnMIBCompliances": casnMIBCompliances,
       "casnMIBCompliance": casnMIBCompliance,
       "casnMIBComplianceRev1": casnMIBComplianceRev1,
       "casnMIBGroups": casnMIBGroups,
       "casnActiveGroup": casnActiveGroup,
       "casnGeneralGroup": casnGeneralGroup,
       "casnActiveGroupSup1": casnActiveGroupSup1}
)
