# SNMP MIB module (DRAFT-MSDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MSDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:54 2026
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
 experimental,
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
    "experimental",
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

msdpMIB = ModuleIdentity(
    (1, 3, 6, 1, 3, 92)
)
if mibBuilder.loadTexts:
    msdpMIB.setLastUpdated("9912160000Z")
if mibBuilder.loadTexts:
    msdpMIB.setOrganization("IETF MSDP Working Group")
if mibBuilder.loadTexts:
    msdpMIB.setContactInfo(" Bill Fenner 75 Willow Road Menlo Park, CA 94025 Phone: +1 650 867 6073 E-mail: fenner@research.att.com Dave Thaler One Microsoft Way Redmond, WA 98052 Phone: +1 425 703 8835 Email: dthaler@microsoft.com")
if mibBuilder.loadTexts:
    msdpMIB.setDescription("An experimental MIB module for MSDP Management.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MsdpMIBobjects_ObjectIdentity = ObjectIdentity
msdpMIBobjects = _MsdpMIBobjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 92, 1)
)
_Msdp_ObjectIdentity = ObjectIdentity
msdp = _Msdp_ObjectIdentity(
    (1, 3, 6, 1, 3, 92, 1, 1)
)
_MsdpEnabled_Type = TruthValue
_MsdpEnabled_Object = MibScalar
msdpEnabled = _MsdpEnabled_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 1),
    _MsdpEnabled_Type()
)
msdpEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    msdpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    msdpEnabled.setDescription("The state of MSDP on this MSDP speaker - globally enabled or disabled.")
_MsdpCacheLifetime_Type = TimeTicks
_MsdpCacheLifetime_Object = MibScalar
msdpCacheLifetime = _MsdpCacheLifetime_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 2),
    _MsdpCacheLifetime_Type()
)
msdpCacheLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    msdpCacheLifetime.setStatus("current")
if mibBuilder.loadTexts:
    msdpCacheLifetime.setDescription("The lifetime given to SA cache entries when created or refreshed. A value of 0 means no SA caching is done by this MSDP speaker.")
_MsdpNumSACacheEntries_Type = Gauge32
_MsdpNumSACacheEntries_Object = MibScalar
msdpNumSACacheEntries = _MsdpNumSACacheEntries_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 3),
    _MsdpNumSACacheEntries_Type()
)
msdpNumSACacheEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpNumSACacheEntries.setStatus("current")
if mibBuilder.loadTexts:
    msdpNumSACacheEntries.setDescription("The total number of entries in the SA Cache table.")
_MsdpRequestsTable_Object = MibTable
msdpRequestsTable = _MsdpRequestsTable_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 4)
)
if mibBuilder.loadTexts:
    msdpRequestsTable.setStatus("current")
if mibBuilder.loadTexts:
    msdpRequestsTable.setDescription("The (conceptual) table listing group ranges and MSDP peers used when deciding where to send an SA Request message when required. If SA Caching is enabled, this table may be empty.")
_MsdpRequestsEntry_Object = MibTableRow
msdpRequestsEntry = _MsdpRequestsEntry_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 4, 1)
)
msdpRequestsEntry.setIndexNames(
    (0, "DRAFT-MSDP-MIB", "msdpRequestsGroupAddress"),
    (0, "DRAFT-MSDP-MIB", "msdpRequestsGroupMask"),
)
if mibBuilder.loadTexts:
    msdpRequestsEntry.setStatus("current")
if mibBuilder.loadTexts:
    msdpRequestsEntry.setDescription("An entry (conceptual row) representing a group range used when deciding where to send an SA Request message.")
_MsdpRequestsGroupAddress_Type = IpAddress
_MsdpRequestsGroupAddress_Object = MibTableColumn
msdpRequestsGroupAddress = _MsdpRequestsGroupAddress_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 4, 1, 1),
    _MsdpRequestsGroupAddress_Type()
)
msdpRequestsGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    msdpRequestsGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    msdpRequestsGroupAddress.setDescription("The group address that, when combined with the mask in this entry, represents the group range for which this peer will service MSDP SA Requests.")
_MsdpRequestsGroupMask_Type = IpAddress
_MsdpRequestsGroupMask_Object = MibTableColumn
msdpRequestsGroupMask = _MsdpRequestsGroupMask_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 4, 1, 2),
    _MsdpRequestsGroupMask_Type()
)
msdpRequestsGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    msdpRequestsGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    msdpRequestsGroupMask.setDescription("The mask that, when combined with the group address in this entry, represents the group range for which this peer will service MSDP SA Requests.")
_MsdpRequestsPeer_Type = IpAddress
_MsdpRequestsPeer_Object = MibTableColumn
msdpRequestsPeer = _MsdpRequestsPeer_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 4, 1, 3),
    _MsdpRequestsPeer_Type()
)
msdpRequestsPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpRequestsPeer.setStatus("current")
if mibBuilder.loadTexts:
    msdpRequestsPeer.setDescription("The peer to which MSDP SA Requests for groups matching this entry's group range will be sent. Must match the INDEX of a row in the msdpPeerTable.")
_MsdpRequestsStatus_Type = RowStatus
_MsdpRequestsStatus_Object = MibTableColumn
msdpRequestsStatus = _MsdpRequestsStatus_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 4, 1, 4),
    _MsdpRequestsStatus_Type()
)
msdpRequestsStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpRequestsStatus.setStatus("current")
if mibBuilder.loadTexts:
    msdpRequestsStatus.setDescription("The status of this row, by which new rows may be added to the table.")
_MsdpPeerTable_Object = MibTable
msdpPeerTable = _MsdpPeerTable_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5)
)
if mibBuilder.loadTexts:
    msdpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerTable.setDescription("The (conceptual) table listing the MSDP speaker's peers.")
_MsdpPeerEntry_Object = MibTableRow
msdpPeerEntry = _MsdpPeerEntry_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1)
)
msdpPeerEntry.setIndexNames(
    (0, "DRAFT-MSDP-MIB", "msdpPeerRemoteAddress"),
)
if mibBuilder.loadTexts:
    msdpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerEntry.setDescription("An entry (conceptual row) representing an MSDP peer.")
_MsdpPeerRemoteAddress_Type = IpAddress
_MsdpPeerRemoteAddress_Object = MibTableColumn
msdpPeerRemoteAddress = _MsdpPeerRemoteAddress_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 1),
    _MsdpPeerRemoteAddress_Type()
)
msdpPeerRemoteAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    msdpPeerRemoteAddress.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerRemoteAddress.setDescription("The address of the remote MSDP peer.")


class _MsdpPeerState_Type(Integer32):
    """Custom type msdpPeerState based on Integer32"""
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
        *(("inactive", 1),
          ("listen", 2),
          ("connecting", 3),
          ("established", 4),
          ("disabled", 5))
    )


_MsdpPeerState_Type.__name__ = "Integer32"
_MsdpPeerState_Object = MibTableColumn
msdpPeerState = _MsdpPeerState_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 3),
    _MsdpPeerState_Type()
)
msdpPeerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerState.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerState.setDescription("The state of the MSDP TCP connection with this peer.")
_MsdpPeerRPFFailures_Type = Counter32
_MsdpPeerRPFFailures_Object = MibTableColumn
msdpPeerRPFFailures = _MsdpPeerRPFFailures_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 4),
    _MsdpPeerRPFFailures_Type()
)
msdpPeerRPFFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerRPFFailures.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerRPFFailures.setDescription("The number of RPF failures on SA messages received from this peer.")
_MsdpPeerInSAs_Type = Counter32
_MsdpPeerInSAs_Object = MibTableColumn
msdpPeerInSAs = _MsdpPeerInSAs_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 5),
    _MsdpPeerInSAs_Type()
)
msdpPeerInSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInSAs.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInSAs.setDescription("The number of MSDP SA messages received on this connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerOutSAs_Type = Counter32
_MsdpPeerOutSAs_Object = MibTableColumn
msdpPeerOutSAs = _MsdpPeerOutSAs_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 6),
    _MsdpPeerOutSAs_Type()
)
msdpPeerOutSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerOutSAs.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerOutSAs.setDescription("The number of MSDP SA messages transmitted on this connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerInSARequests_Type = Counter32
_MsdpPeerInSARequests_Object = MibTableColumn
msdpPeerInSARequests = _MsdpPeerInSARequests_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 7),
    _MsdpPeerInSARequests_Type()
)
msdpPeerInSARequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInSARequests.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInSARequests.setDescription("The number of MSDP SA-Request messages received on this connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerOutSARequests_Type = Counter32
_MsdpPeerOutSARequests_Object = MibTableColumn
msdpPeerOutSARequests = _MsdpPeerOutSARequests_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 8),
    _MsdpPeerOutSARequests_Type()
)
msdpPeerOutSARequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerOutSARequests.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerOutSARequests.setDescription("The number of MSDP SA-Request messages transmitted on this connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerInSAResponses_Type = Counter32
_MsdpPeerInSAResponses_Object = MibTableColumn
msdpPeerInSAResponses = _MsdpPeerInSAResponses_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 9),
    _MsdpPeerInSAResponses_Type()
)
msdpPeerInSAResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInSAResponses.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInSAResponses.setDescription("The number of MSDP SA-Response messages received on this connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerOutSAResponses_Type = Counter32
_MsdpPeerOutSAResponses_Object = MibTableColumn
msdpPeerOutSAResponses = _MsdpPeerOutSAResponses_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 10),
    _MsdpPeerOutSAResponses_Type()
)
msdpPeerOutSAResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerOutSAResponses.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerOutSAResponses.setDescription("The number of MSDP SA Response messages transmitted on this TCP connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerInControlMessages_Type = Counter32
_MsdpPeerInControlMessages_Object = MibTableColumn
msdpPeerInControlMessages = _MsdpPeerInControlMessages_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 11),
    _MsdpPeerInControlMessages_Type()
)
msdpPeerInControlMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInControlMessages.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInControlMessages.setDescription("The total number of MSDP messages received on this TCP connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerOutControlMessages_Type = Counter32
_MsdpPeerOutControlMessages_Object = MibTableColumn
msdpPeerOutControlMessages = _MsdpPeerOutControlMessages_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 12),
    _MsdpPeerOutControlMessages_Type()
)
msdpPeerOutControlMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerOutControlMessages.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerOutControlMessages.setDescription("The total number of MSDP messages transmitted on this TCP connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerInDataPackets_Type = Counter32
_MsdpPeerInDataPackets_Object = MibTableColumn
msdpPeerInDataPackets = _MsdpPeerInDataPackets_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 13),
    _MsdpPeerInDataPackets_Type()
)
msdpPeerInDataPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInDataPackets.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInDataPackets.setDescription("The total number of encapsulated data packets received from this peer. This object should be initialized to zero when the connection is established.")
_MsdpPeerOutDataPackets_Type = Counter32
_MsdpPeerOutDataPackets_Object = MibTableColumn
msdpPeerOutDataPackets = _MsdpPeerOutDataPackets_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 14),
    _MsdpPeerOutDataPackets_Type()
)
msdpPeerOutDataPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerOutDataPackets.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerOutDataPackets.setDescription("The total number of encapsulated data packets sent to this peer. This object should be initialized to zero when the connection is established.")
_MsdpPeerFsmEstablishedTransitions_Type = Counter32
_MsdpPeerFsmEstablishedTransitions_Object = MibTableColumn
msdpPeerFsmEstablishedTransitions = _MsdpPeerFsmEstablishedTransitions_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 15),
    _MsdpPeerFsmEstablishedTransitions_Type()
)
msdpPeerFsmEstablishedTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerFsmEstablishedTransitions.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerFsmEstablishedTransitions.setDescription("The total number of times the MSDP FSM transitioned into the established state.")
_MsdpPeerFsmEstablishedTime_Type = Gauge32
_MsdpPeerFsmEstablishedTime_Object = MibTableColumn
msdpPeerFsmEstablishedTime = _MsdpPeerFsmEstablishedTime_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 16),
    _MsdpPeerFsmEstablishedTime_Type()
)
msdpPeerFsmEstablishedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerFsmEstablishedTime.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerFsmEstablishedTime.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpPeerFsmEstablishedTime.setDescription("This timer indicates how long (in seconds) this peer has been in the Established state or how long since this peer was last in the Established state. It is set to zero when a new peer is configured or the MSDP speaker is booted.")
_MsdpPeerInMessageElapsedTime_Type = Gauge32
_MsdpPeerInMessageElapsedTime_Object = MibTableColumn
msdpPeerInMessageElapsedTime = _MsdpPeerInMessageElapsedTime_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 17),
    _MsdpPeerInMessageElapsedTime_Type()
)
msdpPeerInMessageElapsedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInMessageElapsedTime.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInMessageElapsedTime.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpPeerInMessageElapsedTime.setDescription("Elapsed time in seconds since the last MSDP message was received from the peer. Each time msdpPeerInControlMessages is incremented, the value of this object is set to zero (0).")
_MsdpPeerLocalAddress_Type = IpAddress
_MsdpPeerLocalAddress_Object = MibTableColumn
msdpPeerLocalAddress = _MsdpPeerLocalAddress_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 18),
    _MsdpPeerLocalAddress_Type()
)
msdpPeerLocalAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerLocalAddress.setDescription("The local IP address of this entry's MSDP connection.")


class _MsdpPeerSAAdvPeriod_Type(Integer32):
    """Custom type msdpPeerSAAdvPeriod based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MsdpPeerSAAdvPeriod_Type.__name__ = "Integer32"
_MsdpPeerSAAdvPeriod_Object = MibTableColumn
msdpPeerSAAdvPeriod = _MsdpPeerSAAdvPeriod_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 19),
    _MsdpPeerSAAdvPeriod_Type()
)
msdpPeerSAAdvPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerSAAdvPeriod.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerSAAdvPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpPeerSAAdvPeriod.setDescription("Time interval in seconds for the MinSAAdvertisementInterval MSDP timer.")


class _MsdpPeerConnectRetryInterval_Type(Integer32):
    """Custom type msdpPeerConnectRetryInterval based on Integer32"""
    defaultValue = 120

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MsdpPeerConnectRetryInterval_Type.__name__ = "Integer32"
_MsdpPeerConnectRetryInterval_Object = MibTableColumn
msdpPeerConnectRetryInterval = _MsdpPeerConnectRetryInterval_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 20),
    _MsdpPeerConnectRetryInterval_Type()
)
msdpPeerConnectRetryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerConnectRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerConnectRetryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpPeerConnectRetryInterval.setDescription("Time interval in seconds for the ConnectRetry timer.")


class _MsdpPeerHoldTimeConfigured_Type(Integer32):
    """Custom type msdpPeerHoldTimeConfigured based on Integer32"""
    defaultValue = 90

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(3, 65535),
    )


_MsdpPeerHoldTimeConfigured_Type.__name__ = "Integer32"
_MsdpPeerHoldTimeConfigured_Object = MibTableColumn
msdpPeerHoldTimeConfigured = _MsdpPeerHoldTimeConfigured_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 21),
    _MsdpPeerHoldTimeConfigured_Type()
)
msdpPeerHoldTimeConfigured.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerHoldTimeConfigured.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerHoldTimeConfigured.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpPeerHoldTimeConfigured.setDescription("Time interval in seconds for the Hold Timer configured for this MSDP speaker with this peer.")


class _MsdpPeerKeepAliveConfigured_Type(Integer32):
    """Custom type msdpPeerKeepAliveConfigured based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 21845),
    )


_MsdpPeerKeepAliveConfigured_Type.__name__ = "Integer32"
_MsdpPeerKeepAliveConfigured_Object = MibTableColumn
msdpPeerKeepAliveConfigured = _MsdpPeerKeepAliveConfigured_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 22),
    _MsdpPeerKeepAliveConfigured_Type()
)
msdpPeerKeepAliveConfigured.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerKeepAliveConfigured.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerKeepAliveConfigured.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpPeerKeepAliveConfigured.setDescription("Time interval in seconds for the KeepAlive timer configured for this MSDP speaker with this peer. A reasonable maximum value for this timer would be configured to be one third of that of msdpPeerHoldTimeConfigured. If the value of this object is zero (0), no periodic KEEPALIVE messages are sent to the peer after the MSDP connection has been established.")


class _MsdpPeerDataTtl_Type(Integer32):
    """Custom type msdpPeerDataTtl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MsdpPeerDataTtl_Type.__name__ = "Integer32"
_MsdpPeerDataTtl_Object = MibTableColumn
msdpPeerDataTtl = _MsdpPeerDataTtl_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 23),
    _MsdpPeerDataTtl_Type()
)
msdpPeerDataTtl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerDataTtl.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerDataTtl.setDescription("The minimum TTL a packet is required to have before it may be forwarded using SA encapsulation to this peer.")
_MsdpPeerProcessRequestsFrom_Type = TruthValue
_MsdpPeerProcessRequestsFrom_Object = MibTableColumn
msdpPeerProcessRequestsFrom = _MsdpPeerProcessRequestsFrom_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 24),
    _MsdpPeerProcessRequestsFrom_Type()
)
msdpPeerProcessRequestsFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerProcessRequestsFrom.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerProcessRequestsFrom.setDescription("This object indicates whether or not to process MSDP SA Request messages from this peer. If True(1), MSDP SA Request messages from this peer are processed and replied to (if appropriate) with SA Response messages. If False(2), MSDP SA Request messages from this peer are silently ignored. It defaults to False when msdpCacheLifetime is 0 and True when msdpCacheLifetime is non-0.")
_MsdpPeerStatus_Type = RowStatus
_MsdpPeerStatus_Object = MibTableColumn
msdpPeerStatus = _MsdpPeerStatus_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 25),
    _MsdpPeerStatus_Type()
)
msdpPeerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    msdpPeerStatus.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerStatus.setDescription("The RowStatus object by which peers can be added and deleted. A transition to 'active' will cause the MSDP Start Event to be generated. A transition out of the 'active' state will cause the MSDP Stop Event to be generated. Care should be used in providing write access to this object without adequate authentication.")


class _MsdpPeerRemotePort_Type(Integer32):
    """Custom type msdpPeerRemotePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MsdpPeerRemotePort_Type.__name__ = "Integer32"
_MsdpPeerRemotePort_Object = MibTableColumn
msdpPeerRemotePort = _MsdpPeerRemotePort_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 26),
    _MsdpPeerRemotePort_Type()
)
msdpPeerRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerRemotePort.setDescription("The remote port for the TCP connection between the MSDP peers.")


class _MsdpPeerLocalPort_Type(Integer32):
    """Custom type msdpPeerLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MsdpPeerLocalPort_Type.__name__ = "Integer32"
_MsdpPeerLocalPort_Object = MibTableColumn
msdpPeerLocalPort = _MsdpPeerLocalPort_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 27),
    _MsdpPeerLocalPort_Type()
)
msdpPeerLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerLocalPort.setDescription("The local port for the TCP connection between the MSDP peers.")


class _MsdpPeerEncapsulationState_Type(Integer32):
    """Custom type msdpPeerEncapsulationState based on Integer32"""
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
        *(("default", 1),
          ("received", 2),
          ("advertising", 3),
          ("sent", 4),
          ("agreed", 5),
          ("failed", 6))
    )


_MsdpPeerEncapsulationState_Type.__name__ = "Integer32"
_MsdpPeerEncapsulationState_Object = MibTableColumn
msdpPeerEncapsulationState = _MsdpPeerEncapsulationState_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 28),
    _MsdpPeerEncapsulationState_Type()
)
msdpPeerEncapsulationState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerEncapsulationState.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerEncapsulationState.setDescription("The status of the encapsulation negotiation state machine.")


class _MsdpPeerEncapsulationType_Type(Integer32):
    """Custom type msdpPeerEncapsulationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tcp", 1),
          ("udp", 2),
          ("gre", 3))
    )


_MsdpPeerEncapsulationType_Type.__name__ = "Integer32"
_MsdpPeerEncapsulationType_Object = MibTableColumn
msdpPeerEncapsulationType = _MsdpPeerEncapsulationType_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 29),
    _MsdpPeerEncapsulationType_Type()
)
msdpPeerEncapsulationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerEncapsulationType.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerEncapsulationType.setDescription("The encapsulation in use when encapsulating data in SA messages to this peer.")
_MsdpPeerConnectionAttempts_Type = Counter32
_MsdpPeerConnectionAttempts_Object = MibTableColumn
msdpPeerConnectionAttempts = _MsdpPeerConnectionAttempts_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 30),
    _MsdpPeerConnectionAttempts_Type()
)
msdpPeerConnectionAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerConnectionAttempts.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerConnectionAttempts.setDescription("The number of times the state machine has transitioned from inactive to connecting.")
_MsdpPeerInNotifications_Type = Counter32
_MsdpPeerInNotifications_Object = MibTableColumn
msdpPeerInNotifications = _MsdpPeerInNotifications_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 31),
    _MsdpPeerInNotifications_Type()
)
msdpPeerInNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerInNotifications.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerInNotifications.setDescription("The number of MSDP Notification messages received on this connection. This object should be initialized to zero when the connection is established.")
_MsdpPeerOutNotifications_Type = Counter32
_MsdpPeerOutNotifications_Object = MibTableColumn
msdpPeerOutNotifications = _MsdpPeerOutNotifications_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 32),
    _MsdpPeerOutNotifications_Type()
)
msdpPeerOutNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerOutNotifications.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerOutNotifications.setDescription("The number of MSDP Notification messages transmitted on this connection. This object should be initialized to zero when the connection is established.")


class _MsdpPeerLastError_Type(OctetString):
    """Custom type msdpPeerLastError based on OctetString"""
    defaultHexValue = "0000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_MsdpPeerLastError_Type.__name__ = "OctetString"
_MsdpPeerLastError_Object = MibTableColumn
msdpPeerLastError = _MsdpPeerLastError_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 5, 1, 33),
    _MsdpPeerLastError_Type()
)
msdpPeerLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpPeerLastError.setStatus("current")
if mibBuilder.loadTexts:
    msdpPeerLastError.setDescription("The last error code and subcode seen by this peer on this connection. If no error has occurred, this field is zero. Otherwise, the first byte of this two byte OCTET STRING contains the error code, and the second byte contains the subcode.")
_MsdpSACacheTable_Object = MibTable
msdpSACacheTable = _MsdpSACacheTable_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6)
)
if mibBuilder.loadTexts:
    msdpSACacheTable.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheTable.setDescription("The (conceptual) table listing the MSDP SA advertisements currently in the MSDP speaker's cache.")
_MsdpSACacheEntry_Object = MibTableRow
msdpSACacheEntry = _MsdpSACacheEntry_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1)
)
msdpSACacheEntry.setIndexNames(
    (0, "DRAFT-MSDP-MIB", "msdpSACacheGroupAddr"),
    (0, "DRAFT-MSDP-MIB", "msdpSACacheSourceAddr"),
    (0, "DRAFT-MSDP-MIB", "msdpSACacheOriginRP"),
)
if mibBuilder.loadTexts:
    msdpSACacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheEntry.setDescription("An entry (conceptual row) representing an MSDP SA advert.")
_MsdpSACacheGroupAddr_Type = IpAddress
_MsdpSACacheGroupAddr_Object = MibTableColumn
msdpSACacheGroupAddr = _MsdpSACacheGroupAddr_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 1),
    _MsdpSACacheGroupAddr_Type()
)
msdpSACacheGroupAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    msdpSACacheGroupAddr.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheGroupAddr.setDescription("The group address of the SA Cache entry.")
_MsdpSACacheSourceAddr_Type = IpAddress
_MsdpSACacheSourceAddr_Object = MibTableColumn
msdpSACacheSourceAddr = _MsdpSACacheSourceAddr_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 2),
    _MsdpSACacheSourceAddr_Type()
)
msdpSACacheSourceAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    msdpSACacheSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheSourceAddr.setDescription("The source address of the SA Cache entry.")
_MsdpSACacheOriginRP_Type = IpAddress
_MsdpSACacheOriginRP_Object = MibTableColumn
msdpSACacheOriginRP = _MsdpSACacheOriginRP_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 3),
    _MsdpSACacheOriginRP_Type()
)
msdpSACacheOriginRP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    msdpSACacheOriginRP.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheOriginRP.setDescription("The address of the RP which originated the last SA message accepted for this entry.")
_MsdpSACachePeerLearnedFrom_Type = IpAddress
_MsdpSACachePeerLearnedFrom_Object = MibTableColumn
msdpSACachePeerLearnedFrom = _MsdpSACachePeerLearnedFrom_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 4),
    _MsdpSACachePeerLearnedFrom_Type()
)
msdpSACachePeerLearnedFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSACachePeerLearnedFrom.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACachePeerLearnedFrom.setDescription("The peer from which this SA Cache entry was last accepted. This address must correspond to the msdpPeerRemoteAddress value for a row in the MSDP Peer Table.")
_MsdpSACacheRPFPeer_Type = IpAddress
_MsdpSACacheRPFPeer_Object = MibTableColumn
msdpSACacheRPFPeer = _MsdpSACacheRPFPeer_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 5),
    _MsdpSACacheRPFPeer_Type()
)
msdpSACacheRPFPeer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSACacheRPFPeer.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheRPFPeer.setDescription("The peer from which an SA message corresponding to this cache entry would be accepted (i.e. the RPF peer for msdpSACacheOriginRP). This may be different than msdpSACachePeerLearnedFrom if this entry was created by an MSDP SA-Response. This address must correspond to the msdpPeerRemoteAddress value for a row in the MSDP Peer Table.")
_MsdpSACacheInSAs_Type = Counter32
_MsdpSACacheInSAs_Object = MibTableColumn
msdpSACacheInSAs = _MsdpSACacheInSAs_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 6),
    _MsdpSACacheInSAs_Type()
)
msdpSACacheInSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSACacheInSAs.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheInSAs.setDescription("The number of MSDP SA messages received relevant to this cache entry. This object must be initialized to zero when creating a cache entry.")
_MsdpSACacheInDataPackets_Type = Counter32
_MsdpSACacheInDataPackets_Object = MibTableColumn
msdpSACacheInDataPackets = _MsdpSACacheInDataPackets_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 7),
    _MsdpSACacheInDataPackets_Type()
)
msdpSACacheInDataPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSACacheInDataPackets.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheInDataPackets.setDescription("The number of MSDP encapsulated data packets received relevant to this cache entry. This object must be initialized to zero when creating a cache entry.")
_MsdpSACacheUpTime_Type = TimeTicks
_MsdpSACacheUpTime_Object = MibTableColumn
msdpSACacheUpTime = _MsdpSACacheUpTime_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 8),
    _MsdpSACacheUpTime_Type()
)
msdpSACacheUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSACacheUpTime.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheUpTime.setDescription("The time since this entry was placed in the SA cache.")
_MsdpSACacheExpiryTime_Type = TimeTicks
_MsdpSACacheExpiryTime_Object = MibTableColumn
msdpSACacheExpiryTime = _MsdpSACacheExpiryTime_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 9),
    _MsdpSACacheExpiryTime_Type()
)
msdpSACacheExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSACacheExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheExpiryTime.setDescription("The time remaining before this entry will expire from the SA cache.")
_MsdpSACacheStatus_Type = RowStatus
_MsdpSACacheStatus_Object = MibTableColumn
msdpSACacheStatus = _MsdpSACacheStatus_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 6, 1, 10),
    _MsdpSACacheStatus_Type()
)
msdpSACacheStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    msdpSACacheStatus.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheStatus.setDescription("The status of this row in the table. The only allowable actions are to retreive the status, which will be `active', or to set the status to `destroy' in order to remove this entry from the cache.")
_MsdpTraps_ObjectIdentity = ObjectIdentity
msdpTraps = _MsdpTraps_ObjectIdentity(
    (1, 3, 6, 1, 3, 92, 1, 1, 7)
)
_MsdpMIBConformance_ObjectIdentity = ObjectIdentity
msdpMIBConformance = _MsdpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 92, 1, 1, 8)
)
_MsdpMIBCompliances_ObjectIdentity = ObjectIdentity
msdpMIBCompliances = _MsdpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 92, 1, 1, 8, 1)
)
_MsdpMIBGroups_ObjectIdentity = ObjectIdentity
msdpMIBGroups = _MsdpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 92, 1, 1, 8, 2)
)


class _MsdpSAHoldDownPeriod_Type(Integer32):
    """Custom type msdpSAHoldDownPeriod based on Integer32"""
    defaultValue = 90

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MsdpSAHoldDownPeriod_Type.__name__ = "Integer32"
_MsdpSAHoldDownPeriod_Object = MibScalar
msdpSAHoldDownPeriod = _MsdpSAHoldDownPeriod_Object(
    (1, 3, 6, 1, 3, 92, 1, 1, 9),
    _MsdpSAHoldDownPeriod_Type()
)
msdpSAHoldDownPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    msdpSAHoldDownPeriod.setStatus("current")
if mibBuilder.loadTexts:
    msdpSAHoldDownPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    msdpSAHoldDownPeriod.setDescription("The number of seconds in the MSDP SA Hold-down period")

# Managed Objects groups

msdpMIBGlobalsGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 92, 1, 1, 8, 2, 1)
)
msdpMIBGlobalsGroup.setObjects(
    ("DRAFT-MSDP-MIB", "msdpEnabled")
)
if mibBuilder.loadTexts:
    msdpMIBGlobalsGroup.setStatus("current")
if mibBuilder.loadTexts:
    msdpMIBGlobalsGroup.setDescription("A collection of objects providing information on global MSDP state.")

msdpMIBPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 92, 1, 1, 8, 2, 2)
)
msdpMIBPeerGroup.setObjects(
      *(("DRAFT-MSDP-MIB", "msdpPeerRPFFailures"),
        ("DRAFT-MSDP-MIB", "msdpPeerState"),
        ("DRAFT-MSDP-MIB", "msdpPeerInSAs"),
        ("DRAFT-MSDP-MIB", "msdpPeerOutSAs"),
        ("DRAFT-MSDP-MIB", "msdpPeerInSARequests"),
        ("DRAFT-MSDP-MIB", "msdpPeerOutSARequests"),
        ("DRAFT-MSDP-MIB", "msdpPeerInSAResponses"),
        ("DRAFT-MSDP-MIB", "msdpPeerOutSAResponses"),
        ("DRAFT-MSDP-MIB", "msdpPeerInNotifications"),
        ("DRAFT-MSDP-MIB", "msdpPeerOutNotifications"),
        ("DRAFT-MSDP-MIB", "msdpPeerInControlMessages"),
        ("DRAFT-MSDP-MIB", "msdpPeerOutControlMessages"),
        ("DRAFT-MSDP-MIB", "msdpPeerInDataPackets"),
        ("DRAFT-MSDP-MIB", "msdpPeerOutDataPackets"),
        ("DRAFT-MSDP-MIB", "msdpPeerFsmEstablishedTransitions"),
        ("DRAFT-MSDP-MIB", "msdpPeerFsmEstablishedTime"),
        ("DRAFT-MSDP-MIB", "msdpPeerLocalAddress"),
        ("DRAFT-MSDP-MIB", "msdpPeerRemotePort"),
        ("DRAFT-MSDP-MIB", "msdpPeerLocalPort"),
        ("DRAFT-MSDP-MIB", "msdpPeerSAAdvPeriod"),
        ("DRAFT-MSDP-MIB", "msdpPeerConnectRetryInterval"),
        ("DRAFT-MSDP-MIB", "msdpPeerHoldTimeConfigured"),
        ("DRAFT-MSDP-MIB", "msdpPeerKeepAliveConfigured"),
        ("DRAFT-MSDP-MIB", "msdpPeerInMessageElapsedTime"),
        ("DRAFT-MSDP-MIB", "msdpPeerDataTtl"),
        ("DRAFT-MSDP-MIB", "msdpPeerProcessRequestsFrom"),
        ("DRAFT-MSDP-MIB", "msdpPeerEncapsulationState"),
        ("DRAFT-MSDP-MIB", "msdpPeerEncapsulationType"),
        ("DRAFT-MSDP-MIB", "msdpPeerConnectionAttempts"),
        ("DRAFT-MSDP-MIB", "msdpPeerLastError"),
        ("DRAFT-MSDP-MIB", "msdpPeerStatus"))
)
if mibBuilder.loadTexts:
    msdpMIBPeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    msdpMIBPeerGroup.setDescription("A collection of objects for managing MSDP peers.")

msdpSACacheGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 92, 1, 1, 8, 2, 3)
)
msdpSACacheGroup.setObjects(
      *(("DRAFT-MSDP-MIB", "msdpCacheLifetime"),
        ("DRAFT-MSDP-MIB", "msdpNumSACacheEntries"),
        ("DRAFT-MSDP-MIB", "msdpSAHoldDownPeriod"),
        ("DRAFT-MSDP-MIB", "msdpSACachePeerLearnedFrom"),
        ("DRAFT-MSDP-MIB", "msdpSACacheRPFPeer"),
        ("DRAFT-MSDP-MIB", "msdpSACacheInSAs"),
        ("DRAFT-MSDP-MIB", "msdpSACacheInDataPackets"),
        ("DRAFT-MSDP-MIB", "msdpSACacheUpTime"),
        ("DRAFT-MSDP-MIB", "msdpSACacheExpiryTime"),
        ("DRAFT-MSDP-MIB", "msdpSACacheStatus"))
)
if mibBuilder.loadTexts:
    msdpSACacheGroup.setStatus("current")
if mibBuilder.loadTexts:
    msdpSACacheGroup.setDescription("A collection of objects for managing MSDP SA cache entries.")


# Notification objects

msdpEstablished = NotificationType(
    (1, 3, 6, 1, 3, 92, 1, 1, 7, 1)
)
msdpEstablished.setObjects(
    ("DRAFT-MSDP-MIB", "msdpPeerFsmEstablishedTransitions")
)
if mibBuilder.loadTexts:
    msdpEstablished.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    msdpEstablished.setDescription("The MSDP Established event is generated when the MSDP FSM enters the ESTABLISHED state.")

msdpBackwardTransition = NotificationType(
    (1, 3, 6, 1, 3, 92, 1, 1, 7, 2)
)
msdpBackwardTransition.setObjects(
    ("DRAFT-MSDP-MIB", "msdpPeerState")
)
if mibBuilder.loadTexts:
    msdpBackwardTransition.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    msdpBackwardTransition.setDescription("The MSDPBackwardTransition Event is generated when the MSDP FSM moves from a higher numbered state to a lower numbered state.")


# Notifications groups


# Agent capabilities


# Module compliance

msdpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 92, 1, 1, 8, 1, 1)
)
msdpMIBCompliance.setObjects(
      *(("DRAFT-MSDP-MIB", "msdpMIBGlobalsGroup"),
        ("DRAFT-MSDP-MIB", "msdpSACacheGroup"))
)
if mibBuilder.loadTexts:
    msdpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    msdpMIBCompliance.setDescription("The compliance statement for entities which implement the MSDP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DRAFT-MSDP-MIB",
    **{"msdpMIB": msdpMIB,
       "msdpMIBobjects": msdpMIBobjects,
       "msdp": msdp,
       "msdpEnabled": msdpEnabled,
       "msdpCacheLifetime": msdpCacheLifetime,
       "msdpNumSACacheEntries": msdpNumSACacheEntries,
       "msdpRequestsTable": msdpRequestsTable,
       "msdpRequestsEntry": msdpRequestsEntry,
       "msdpRequestsGroupAddress": msdpRequestsGroupAddress,
       "msdpRequestsGroupMask": msdpRequestsGroupMask,
       "msdpRequestsPeer": msdpRequestsPeer,
       "msdpRequestsStatus": msdpRequestsStatus,
       "msdpPeerTable": msdpPeerTable,
       "msdpPeerEntry": msdpPeerEntry,
       "msdpPeerRemoteAddress": msdpPeerRemoteAddress,
       "msdpPeerState": msdpPeerState,
       "msdpPeerRPFFailures": msdpPeerRPFFailures,
       "msdpPeerInSAs": msdpPeerInSAs,
       "msdpPeerOutSAs": msdpPeerOutSAs,
       "msdpPeerInSARequests": msdpPeerInSARequests,
       "msdpPeerOutSARequests": msdpPeerOutSARequests,
       "msdpPeerInSAResponses": msdpPeerInSAResponses,
       "msdpPeerOutSAResponses": msdpPeerOutSAResponses,
       "msdpPeerInControlMessages": msdpPeerInControlMessages,
       "msdpPeerOutControlMessages": msdpPeerOutControlMessages,
       "msdpPeerInDataPackets": msdpPeerInDataPackets,
       "msdpPeerOutDataPackets": msdpPeerOutDataPackets,
       "msdpPeerFsmEstablishedTransitions": msdpPeerFsmEstablishedTransitions,
       "msdpPeerFsmEstablishedTime": msdpPeerFsmEstablishedTime,
       "msdpPeerInMessageElapsedTime": msdpPeerInMessageElapsedTime,
       "msdpPeerLocalAddress": msdpPeerLocalAddress,
       "msdpPeerSAAdvPeriod": msdpPeerSAAdvPeriod,
       "msdpPeerConnectRetryInterval": msdpPeerConnectRetryInterval,
       "msdpPeerHoldTimeConfigured": msdpPeerHoldTimeConfigured,
       "msdpPeerKeepAliveConfigured": msdpPeerKeepAliveConfigured,
       "msdpPeerDataTtl": msdpPeerDataTtl,
       "msdpPeerProcessRequestsFrom": msdpPeerProcessRequestsFrom,
       "msdpPeerStatus": msdpPeerStatus,
       "msdpPeerRemotePort": msdpPeerRemotePort,
       "msdpPeerLocalPort": msdpPeerLocalPort,
       "msdpPeerEncapsulationState": msdpPeerEncapsulationState,
       "msdpPeerEncapsulationType": msdpPeerEncapsulationType,
       "msdpPeerConnectionAttempts": msdpPeerConnectionAttempts,
       "msdpPeerInNotifications": msdpPeerInNotifications,
       "msdpPeerOutNotifications": msdpPeerOutNotifications,
       "msdpPeerLastError": msdpPeerLastError,
       "msdpSACacheTable": msdpSACacheTable,
       "msdpSACacheEntry": msdpSACacheEntry,
       "msdpSACacheGroupAddr": msdpSACacheGroupAddr,
       "msdpSACacheSourceAddr": msdpSACacheSourceAddr,
       "msdpSACacheOriginRP": msdpSACacheOriginRP,
       "msdpSACachePeerLearnedFrom": msdpSACachePeerLearnedFrom,
       "msdpSACacheRPFPeer": msdpSACacheRPFPeer,
       "msdpSACacheInSAs": msdpSACacheInSAs,
       "msdpSACacheInDataPackets": msdpSACacheInDataPackets,
       "msdpSACacheUpTime": msdpSACacheUpTime,
       "msdpSACacheExpiryTime": msdpSACacheExpiryTime,
       "msdpSACacheStatus": msdpSACacheStatus,
       "msdpTraps": msdpTraps,
       "msdpEstablished": msdpEstablished,
       "msdpBackwardTransition": msdpBackwardTransition,
       "msdpMIBConformance": msdpMIBConformance,
       "msdpMIBCompliances": msdpMIBCompliances,
       "msdpMIBCompliance": msdpMIBCompliance,
       "msdpMIBGroups": msdpMIBGroups,
       "msdpMIBGlobalsGroup": msdpMIBGlobalsGroup,
       "msdpMIBPeerGroup": msdpMIBPeerGroup,
       "msdpSACacheGroup": msdpSACacheGroup,
       "msdpSAHoldDownPeriod": msdpSAHoldDownPeriod}
)
