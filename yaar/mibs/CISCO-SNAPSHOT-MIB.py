# SNMP MIB module (CISCO-SNAPSHOT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNAPSHOT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:21 2026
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

(CiscoNetworkAddress,
 CiscoNetworkProtocol) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoNetworkAddress",
    "CiscoNetworkProtocol")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSnapshotMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 19)
)
if mibBuilder.loadTexts:
    ciscoSnapshotMIB.setRevisions(
        ("1995-08-15 00:00",
         "1995-03-21 00:00",
         "1995-01-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnapshotMIB.setLastUpdated("9508150000Z")
if mibBuilder.loadTexts:
    ciscoSnapshotMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnapshotMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnapshotMIB.setDescription("Snapshot routing MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSnapshotMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSnapshotMIBObjects = _CiscoSnapshotMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1)
)
_CiscoSnapshotForceActive_Type = Integer32
_CiscoSnapshotForceActive_Object = MibScalar
ciscoSnapshotForceActive = _CiscoSnapshotForceActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 1),
    _CiscoSnapshotForceActive_Type()
)
ciscoSnapshotForceActive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoSnapshotForceActive.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotForceActive.setDescription("Forces the snapshot state to active for all entries of the ciscoSnapshotActivityTable whose ciscoSnapshotIfIndex value is specified as parameter. The interface associated with ciscoSnapshotIfIndex must be a client interface. Retrieval of this object will return the value of the ciscoSnapshotIfIndex that was last forced into the active state, or 0 if no interfaces have been forced into the active state since the router was reset")
_CiscoSnapshotInterfaceTable_Object = MibTable
ciscoSnapshotInterfaceTable = _CiscoSnapshotInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoSnapshotInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotInterfaceTable.setDescription("A list of Snapshot Routing configuration entries.")
_CiscoSnapshotInterfaceEntry_Object = MibTableRow
ciscoSnapshotInterfaceEntry = _CiscoSnapshotInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1)
)
ciscoSnapshotInterfaceEntry.setIndexNames(
    (0, "CISCO-SNAPSHOT-MIB", "ciscoSnapshotIfIndex"),
)
if mibBuilder.loadTexts:
    ciscoSnapshotInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotInterfaceEntry.setDescription("A Snapshot Routing configuration entry. A management station wishing to create an entry should create the associated instance of the row status object. It should also modify, either in the same or in successive PDUs, the values for the other objects if the defaults are not appropriate. Once the appropriate instance of all the configuration objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo. In order to prevent inactive (notReady, or notInService) entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of creation.")
_CiscoSnapshotIfIndex_Type = InterfaceIndex
_CiscoSnapshotIfIndex_Object = MibTableColumn
ciscoSnapshotIfIndex = _CiscoSnapshotIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 1),
    _CiscoSnapshotIfIndex_Type()
)
ciscoSnapshotIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoSnapshotIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotIfIndex.setDescription("The interface to which this entry pertains.")


class _CiscoSnapshotClient_Type(TruthValue):
    """Custom type ciscoSnapshotClient based on TruthValue"""
    defaultValue = 1


_CiscoSnapshotClient_Type.__name__ = "TruthValue"
_CiscoSnapshotClient_Object = MibTableColumn
ciscoSnapshotClient = _CiscoSnapshotClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 2),
    _CiscoSnapshotClient_Type()
)
ciscoSnapshotClient.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoSnapshotClient.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotClient.setDescription("When true, this router is the client snapshot router on the interface. When false, this router is the server snapshot router on the interface.")


class _CiscoSnapshotDialer_Type(TruthValue):
    """Custom type ciscoSnapshotDialer based on TruthValue"""
    defaultValue = 2


_CiscoSnapshotDialer_Type.__name__ = "TruthValue"
_CiscoSnapshotDialer_Object = MibTableColumn
ciscoSnapshotDialer = _CiscoSnapshotDialer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 3),
    _CiscoSnapshotDialer_Type()
)
ciscoSnapshotDialer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoSnapshotDialer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotDialer.setDescription("Indicates whether or not snapshot routing on this interface uses Dial-on-Demand routing.")


class _CiscoSnapshotActiveInterval_Type(Integer32):
    """Custom type ciscoSnapshotActiveInterval based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 1000),
    )


_CiscoSnapshotActiveInterval_Type.__name__ = "Integer32"
_CiscoSnapshotActiveInterval_Object = MibTableColumn
ciscoSnapshotActiveInterval = _CiscoSnapshotActiveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 4),
    _CiscoSnapshotActiveInterval_Type()
)
ciscoSnapshotActiveInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoSnapshotActiveInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotActiveInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoSnapshotActiveInterval.setDescription("The amount of time during which routes may be exchanged between the client and server routers.")


class _CiscoSnapshotQuietInterval_Type(Integer32):
    """Custom type ciscoSnapshotQuietInterval based on Integer32"""
    defaultValue = 8

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(8, 100000),
    )


_CiscoSnapshotQuietInterval_Type.__name__ = "Integer32"
_CiscoSnapshotQuietInterval_Object = MibTableColumn
ciscoSnapshotQuietInterval = _CiscoSnapshotQuietInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 5),
    _CiscoSnapshotQuietInterval_Type()
)
ciscoSnapshotQuietInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoSnapshotQuietInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotQuietInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoSnapshotQuietInterval.setDescription("The amount of time during which routes are retained and frozen between active periods. An instance of this object may only be present if the value of the associated ciscoSnapshotClient object is true.")
_CiscoSnapshotRetryInterval_Type = Integer32
_CiscoSnapshotRetryInterval_Object = MibTableColumn
ciscoSnapshotRetryInterval = _CiscoSnapshotRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 6),
    _CiscoSnapshotRetryInterval_Type()
)
ciscoSnapshotRetryInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotRetryInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoSnapshotRetryInterval.setDescription("The amount of time to wait and retry a route exchange if an active period elapses with no routes being exchanged. For example, if an interface is down (or a DDR phone number is busy, or a DDR interface is unavailable) during the active interval, instead of waiting for the amount of time specified by ciscoSnapshotQuietTime to elapse before an attempt is made to exchange routing updates again, the attempt is made after the amount of time specified by this object has elapsed. This value is calculated automatically based on the ciscoSnapshotActiveInterval. An instance of this object may only be present if the value of the associated ciscoSnapshotClient object is true.")


class _CiscoSnapshotIfUpAction_Type(Integer32):
    """Custom type ciscoSnapshotIfUpAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("goActive", 1),
          ("noAction", 2))
    )


_CiscoSnapshotIfUpAction_Type.__name__ = "Integer32"
_CiscoSnapshotIfUpAction_Object = MibTableColumn
ciscoSnapshotIfUpAction = _CiscoSnapshotIfUpAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 7),
    _CiscoSnapshotIfUpAction_Type()
)
ciscoSnapshotIfUpAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoSnapshotIfUpAction.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotIfUpAction.setDescription("This object controls the action that takes place when the interface associated with this entry transitions to the `up' state while snapshot routing on the interface is in quiet mode. A value of goActive will cause the immediate transition to the active state. A value of noAction will cause no such transition. Instead, the transition to the active state will occur normally when the current quiet period has expired. Going active immediately incurs extra routing protocol overhead, but allows a fresh set of routing updates be exchanged each time the line is brought up. This is useful in a Dial-on-Demand routing environment. An instance of this object may only be present if the value of the associated ciscoSnapshotClient object is true.")
_CiscoSnapshotRowStatus_Type = RowStatus
_CiscoSnapshotRowStatus_Object = MibTableColumn
ciscoSnapshotRowStatus = _CiscoSnapshotRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 2, 1, 8),
    _CiscoSnapshotRowStatus_Type()
)
ciscoSnapshotRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoSnapshotRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotRowStatus.setDescription("The status of this table entry. Once the entry status is set to active, the snapshot routing process will be enabled for this interface.")
_CiscoSnapshotActivityTable_Object = MibTable
ciscoSnapshotActivityTable = _CiscoSnapshotActivityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoSnapshotActivityTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityTable.setDescription("A list of snapshot routing activity entries.")
_CiscoSnapshotActivityEntry_Object = MibTableRow
ciscoSnapshotActivityEntry = _CiscoSnapshotActivityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1)
)
ciscoSnapshotActivityEntry.setIndexNames(
    (0, "CISCO-SNAPSHOT-MIB", "ciscoSnapshotIfIndex"),
    (0, "CISCO-SNAPSHOT-MIB", "ciscoSnapshotActivityIndex"),
)
if mibBuilder.loadTexts:
    ciscoSnapshotActivityEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityEntry.setDescription("A snapshot routing activity entry. Entries in this table are added for active row entries in the ciscoSnapshotInterfaceTable. If a row entry in the ciscoSnapshotInterfaceTable is set to notInService, or deleted, associated entries in this table will be deleted. Note that if the associated row in the ciscoSnapshotInterfaceTable is for a server router, entries in this table will only be present when the server is actively involved in snapshot routing updates.")


class _CiscoSnapshotActivityIndex_Type(Integer32):
    """Custom type ciscoSnapshotActivityIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoSnapshotActivityIndex_Type.__name__ = "Integer32"
_CiscoSnapshotActivityIndex_Object = MibTableColumn
ciscoSnapshotActivityIndex = _CiscoSnapshotActivityIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 1),
    _CiscoSnapshotActivityIndex_Type()
)
ciscoSnapshotActivityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityIndex.setDescription("An index value that uniquely identifies a Snapshot Activity Entry on a given interface.")


class _CiscoSnapshotActivityState_Type(Integer32):
    """Custom type ciscoSnapshotActivityState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("quiet", 2),
          ("serverPostActive", 3),
          ("transitionToQuiet", 4),
          ("transitionToActive", 5),
          ("limbo", 6))
    )


_CiscoSnapshotActivityState_Type.__name__ = "Integer32"
_CiscoSnapshotActivityState_Object = MibTableColumn
ciscoSnapshotActivityState = _CiscoSnapshotActivityState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 2),
    _CiscoSnapshotActivityState_Type()
)
ciscoSnapshotActivityState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityState.setDescription("The current state of snapshot routing for this entry. active means that routing information may be exchanged. quiet, only present on a client snapshot interface, means that routes are frozen, and that no routing information may be exchanged until the active state is reentered. serverPostActive, only present on a server snapshot interface, means that the active period has expired, but routing information will still be accepted from (but not sent to) the associated client router. transitionToQuiet, and transitionToActive, only present on a client, are temporary states entered after the active state, wherein any down to up transition of the interface will cause a move to the quiet or active state, respectively. limbo is a temporary state for activity blocks that are in the process of being created or destroyed.")
_CiscoSnapshotActivityTimer_Type = Integer32
_CiscoSnapshotActivityTimer_Object = MibTableColumn
ciscoSnapshotActivityTimer = _CiscoSnapshotActivityTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 3),
    _CiscoSnapshotActivityTimer_Type()
)
ciscoSnapshotActivityTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityTimer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoSnapshotActivityTimer.setDescription("The amount of time remaining in the current state.")
_CiscoSnapshotExchangeTimer_Type = Integer32
_CiscoSnapshotExchangeTimer_Object = MibTableColumn
ciscoSnapshotExchangeTimer = _CiscoSnapshotExchangeTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 4),
    _CiscoSnapshotExchangeTimer_Type()
)
ciscoSnapshotExchangeTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotExchangeTimer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotExchangeTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoSnapshotExchangeTimer.setDescription("The amount of time during the last active state, in which protocol exchanges occurred. The minimum time required to allow updates to be exchanged for a 'successfull update cycle' is the greater of 3 minutes, or 1/2 the active time. If the ciscoSnapshotExchangeTimer is less than this, the quiet state will use the retry interval to determine when next to go active. An instance of this object will only be present when the associated value of ciscoSnapshotClient is true for this interface.")
_CiscoSnapshotDialerMap_Type = Integer32
_CiscoSnapshotDialerMap_Object = MibTableColumn
ciscoSnapshotDialerMap = _CiscoSnapshotDialerMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 5),
    _CiscoSnapshotDialerMap_Type()
)
ciscoSnapshotDialerMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotDialerMap.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotDialerMap.setDescription("Index of the dialer map entry associated with this snapshot activity record. A value of 0 indicates that no dialer map is associated with this entry. An instance of this object will only be present when the associated value of ciscoSnapshotDialer is true.")
_CiscoSnapshotSourceProtocol_Type = CiscoNetworkProtocol
_CiscoSnapshotSourceProtocol_Object = MibTableColumn
ciscoSnapshotSourceProtocol = _CiscoSnapshotSourceProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 6),
    _CiscoSnapshotSourceProtocol_Type()
)
ciscoSnapshotSourceProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotSourceProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotSourceProtocol.setDescription("The protocol of the host that initiated the snapshot routing activity associated with this record. An instance of this object will only be present when the associated value of ciscoSnapshotClient is false.")
_CiscoSnapshotSourceAddress_Type = CiscoNetworkAddress
_CiscoSnapshotSourceAddress_Object = MibTableColumn
ciscoSnapshotSourceAddress = _CiscoSnapshotSourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 7),
    _CiscoSnapshotSourceAddress_Type()
)
ciscoSnapshotSourceAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotSourceAddress.setDescription("The address of the host that initiated the snapshot routing activity associated with this record. An instance of this object will only be present when the associated value of ciscoSnapshotClient is false.")


class _CiscoSnapshotProtocolsExchanged_Type(OctetString):
    """Custom type ciscoSnapshotProtocolsExchanged based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 4),
    )


_CiscoSnapshotProtocolsExchanged_Type.__name__ = "OctetString"
_CiscoSnapshotProtocolsExchanged_Object = MibTableColumn
ciscoSnapshotProtocolsExchanged = _CiscoSnapshotProtocolsExchanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 1, 3, 1, 8),
    _CiscoSnapshotProtocolsExchanged_Type()
)
ciscoSnapshotProtocolsExchanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSnapshotProtocolsExchanged.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotProtocolsExchanged.setDescription("An array of bits that indicates whether or not routing information has been exchanged for all protocols. The most significant bit of the first octet represents the protocol associated with CiscoNetworkProtocol value of 0; the least significant bit of the first octet represents the protocol associated with CiscoNetworkProtocol value of 7; the most significant bit of the second octet represents the protocol associated with the CiscoNetworkProtocol value of 8; and so forth. Routing information for a given protocol has been exchanged if the associated bit is set. An instance of this object will only be present when the associated value of ciscoSnapshotClient is true.")
_CiscoSnapshotMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSnapshotMIBConformance = _CiscoSnapshotMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 2)
)
_CiscoSnapshotMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSnapshotMIBCompliances = _CiscoSnapshotMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 2, 1)
)
_CiscoSnapshotMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSnapshotMIBGroups = _CiscoSnapshotMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 2, 2)
)

# Managed Objects groups

ciscoSnapshotMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 2, 2, 1)
)
ciscoSnapshotMIBGroup.setObjects(
      *(("CISCO-SNAPSHOT-MIB", "ciscoSnapshotForceActive"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotClient"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotDialer"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotActiveInterval"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotQuietInterval"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotRetryInterval"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotIfUpAction"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotRowStatus"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotActivityState"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotActivityTimer"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotExchangeTimer"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotDialerMap"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotSourceProtocol"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotSourceAddress"),
        ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotProtocolsExchanged"))
)
if mibBuilder.loadTexts:
    ciscoSnapshotMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnapshotMIBGroup.setDescription("A collection of objects providing snapshot routing ability to a Cisco agent.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSnapshotMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 19, 2, 1, 1)
)
ciscoSnapshotMIBCompliance.setObjects(
    ("CISCO-SNAPSHOT-MIB", "ciscoSnapshotMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoSnapshotMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnapshotMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Snapshot MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNAPSHOT-MIB",
    **{"ciscoSnapshotMIB": ciscoSnapshotMIB,
       "ciscoSnapshotMIBObjects": ciscoSnapshotMIBObjects,
       "ciscoSnapshotForceActive": ciscoSnapshotForceActive,
       "ciscoSnapshotInterfaceTable": ciscoSnapshotInterfaceTable,
       "ciscoSnapshotInterfaceEntry": ciscoSnapshotInterfaceEntry,
       "ciscoSnapshotIfIndex": ciscoSnapshotIfIndex,
       "ciscoSnapshotClient": ciscoSnapshotClient,
       "ciscoSnapshotDialer": ciscoSnapshotDialer,
       "ciscoSnapshotActiveInterval": ciscoSnapshotActiveInterval,
       "ciscoSnapshotQuietInterval": ciscoSnapshotQuietInterval,
       "ciscoSnapshotRetryInterval": ciscoSnapshotRetryInterval,
       "ciscoSnapshotIfUpAction": ciscoSnapshotIfUpAction,
       "ciscoSnapshotRowStatus": ciscoSnapshotRowStatus,
       "ciscoSnapshotActivityTable": ciscoSnapshotActivityTable,
       "ciscoSnapshotActivityEntry": ciscoSnapshotActivityEntry,
       "ciscoSnapshotActivityIndex": ciscoSnapshotActivityIndex,
       "ciscoSnapshotActivityState": ciscoSnapshotActivityState,
       "ciscoSnapshotActivityTimer": ciscoSnapshotActivityTimer,
       "ciscoSnapshotExchangeTimer": ciscoSnapshotExchangeTimer,
       "ciscoSnapshotDialerMap": ciscoSnapshotDialerMap,
       "ciscoSnapshotSourceProtocol": ciscoSnapshotSourceProtocol,
       "ciscoSnapshotSourceAddress": ciscoSnapshotSourceAddress,
       "ciscoSnapshotProtocolsExchanged": ciscoSnapshotProtocolsExchanged,
       "ciscoSnapshotMIBConformance": ciscoSnapshotMIBConformance,
       "ciscoSnapshotMIBCompliances": ciscoSnapshotMIBCompliances,
       "ciscoSnapshotMIBCompliance": ciscoSnapshotMIBCompliance,
       "ciscoSnapshotMIBGroups": ciscoSnapshotMIBGroups,
       "ciscoSnapshotMIBGroup": ciscoSnapshotMIBGroup}
)
