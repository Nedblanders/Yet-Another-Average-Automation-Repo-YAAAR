# SNMP MIB module (CISCO-IETF-MSDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-MSDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:10 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfMsdpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130)
)
if mibBuilder.loadTexts:
    ciscoIetfMsdpMIB.setRevisions(
        ("2006-05-19 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfMsdpMIB.setLastUpdated("200605190000Z")
if mibBuilder.loadTexts:
    ciscoIetfMsdpMIB.setOrganization("IETF MBONED Working Group")
if mibBuilder.loadTexts:
    ciscoIetfMsdpMIB.setContactInfo("Cisco Systems Customer Service 170 West Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS Email: q-multicast@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfMsdpMIB.setDescription("An experimental MIB module for MSDP Management and Monitoring. Version draft-ietf-mboned-msdp-mib-01.txt is ciscoized")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CMsdpMIBobjects_ObjectIdentity = ObjectIdentity
cMsdpMIBobjects = _CMsdpMIBobjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1)
)
_CMsdp_ObjectIdentity = ObjectIdentity
cMsdp = _CMsdp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1)
)
_CMsdpTraps_ObjectIdentity = ObjectIdentity
cMsdpTraps = _CMsdpTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 0)
)
_CMsdpEnabled_Type = TruthValue
_CMsdpEnabled_Object = MibScalar
cMsdpEnabled = _CMsdpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 1),
    _CMsdpEnabled_Type()
)
cMsdpEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMsdpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpEnabled.setDescription("The state of MSDP on this MSDP speaker - globally enabled or disabled. Changes to this object should be stored to non-volatile memory.")
_CMsdpCacheLifetime_Type = TimeTicks
_CMsdpCacheLifetime_Object = MibScalar
cMsdpCacheLifetime = _CMsdpCacheLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 2),
    _CMsdpCacheLifetime_Type()
)
cMsdpCacheLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMsdpCacheLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpCacheLifetime.setReference("RFC 3618 section 5.3")
if mibBuilder.loadTexts:
    cMsdpCacheLifetime.setDescription("The lifetime given to SA cache entries when created or refreshed. This is the [SA-State-Period] in the MSDP spec. A value of 0 means no SA caching is done by this MSDP speaker. Changes to this object should be stored to non-volatile memory. This object does not measure time per se; instead, it is the delta from the time at which an SA message is received at which it should be expired if not refreshed. (i.e., it is the value of cMsdpSACacheExpiryTime immediately after receiving an SA message applying to that row.) As such, TimeInterval would be a more appropriate SYNTAX; it remains TimeTicks for backwards compatability.")
_CMsdpNumSACacheEntries_Type = Gauge32
_CMsdpNumSACacheEntries_Object = MibScalar
cMsdpNumSACacheEntries = _CMsdpNumSACacheEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 3),
    _CMsdpNumSACacheEntries_Type()
)
cMsdpNumSACacheEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpNumSACacheEntries.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpNumSACacheEntries.setDescription("The total number of entries in the SA Cache table.")
_CMsdpRequestsTable_Object = MibTable
cMsdpRequestsTable = _CMsdpRequestsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cMsdpRequestsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpRequestsTable.setDescription("The (conceptual) table listing group ranges and MSDP peers used when deciding where to send an SA Request message when required. If SA Requests are not enabled, this table may be empty. In order to choose a peer to whom to send an SA Request for a given group G, the subset of entries in this table whose (cMsdpRequestsPeerType, cMsdpRequestsPeer) tuple represents a peer whose cMsdpPeerState is established are examined. The set is further reduced by examining only those entries for which cMsdpPeerRequestsGroupAddressType equals the address type of G, and the entries with the highest value of cMsdpRequestsGroupPrefix are considered, where the group G falls within the range described by the combination of cMsdpRequestsGroup and cMsdpRequestsGroupPrefix. (This sequence is commonly known as a 'longest-match' lookup.) Finally, if multiple entries remain, the entry with the lowest value of cMsdpRequestsPriority is chosen. The SA Request message is sent to the peer described by this row.")
_CMsdpRequestsEntry_Object = MibTableRow
cMsdpRequestsEntry = _CMsdpRequestsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 4, 1)
)
cMsdpRequestsEntry.setIndexNames(
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpRequestsGroupAddress"),
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpRequestsGroupMask"),
)
if mibBuilder.loadTexts:
    cMsdpRequestsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpRequestsEntry.setDescription("An entry (conceptual row) representing a group range used when deciding where to send an SA Request message.")
_CMsdpRequestsGroupAddress_Type = IpAddress
_CMsdpRequestsGroupAddress_Object = MibTableColumn
cMsdpRequestsGroupAddress = _CMsdpRequestsGroupAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 4, 1, 1),
    _CMsdpRequestsGroupAddress_Type()
)
cMsdpRequestsGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpRequestsGroupAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpRequestsGroupAddress.setDescription("The group address that, when combined with the mask in this entry, represents the group range to which this row applies.")
_CMsdpRequestsGroupMask_Type = IpAddress
_CMsdpRequestsGroupMask_Object = MibTableColumn
cMsdpRequestsGroupMask = _CMsdpRequestsGroupMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 4, 1, 2),
    _CMsdpRequestsGroupMask_Type()
)
cMsdpRequestsGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpRequestsGroupMask.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpRequestsGroupMask.setDescription("The mask that, when combined with the group address in this entry, represents the group range to which this row applies.")
_CMsdpRequestsPeer_Type = IpAddress
_CMsdpRequestsPeer_Object = MibTableColumn
cMsdpRequestsPeer = _CMsdpRequestsPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 4, 1, 3),
    _CMsdpRequestsPeer_Type()
)
cMsdpRequestsPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpRequestsPeer.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpRequestsPeer.setDescription("The peer to which MSDP SA Requests for groups matching this entry's group range will be sent. This object combined with cMsdpRequestsPeerType must match the INDEX of a row in the cMsdpPeerTable, and to be considered, this peer's cMsdpPeerState must be established.")
_CMsdpRequestsStatus_Type = RowStatus
_CMsdpRequestsStatus_Object = MibTableColumn
cMsdpRequestsStatus = _CMsdpRequestsStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 4, 1, 4),
    _CMsdpRequestsStatus_Type()
)
cMsdpRequestsStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpRequestsStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpRequestsStatus.setDescription("The status of this row, by which new rows may be added to the table or old rows may be deleted.")
_CMsdpPeerTable_Object = MibTable
cMsdpPeerTable = _CMsdpPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cMsdpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerTable.setDescription("The (conceptual) table listing the MSDP speaker's peers.")
_CMsdpPeerEntry_Object = MibTableRow
cMsdpPeerEntry = _CMsdpPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1)
)
cMsdpPeerEntry.setIndexNames(
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpPeerRemoteAddress"),
)
if mibBuilder.loadTexts:
    cMsdpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerEntry.setDescription("An entry (conceptual row) representing an MSDP peer. If row creation is supported, dynamically added rows are added to the system's stable configuration (corresponding to a StorageType value of nonVolatile). ")
_CMsdpPeerRemoteAddress_Type = IpAddress
_CMsdpPeerRemoteAddress_Object = MibTableColumn
cMsdpPeerRemoteAddress = _CMsdpPeerRemoteAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 1),
    _CMsdpPeerRemoteAddress_Type()
)
cMsdpPeerRemoteAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpPeerRemoteAddress.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerRemoteAddress.setDescription("The address of the remote MSDP peer.")


class _CMsdpPeerState_Type(Integer32):
    """Custom type cMsdpPeerState based on Integer32"""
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


_CMsdpPeerState_Type.__name__ = "Integer32"
_CMsdpPeerState_Object = MibTableColumn
cMsdpPeerState = _CMsdpPeerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 3),
    _CMsdpPeerState_Type()
)
cMsdpPeerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerState.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerState.setDescription("The state of the MSDP TCP connection with this peer.")
_CMsdpPeerRPFFailures_Type = Counter32
_CMsdpPeerRPFFailures_Object = MibTableColumn
cMsdpPeerRPFFailures = _CMsdpPeerRPFFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 4),
    _CMsdpPeerRPFFailures_Type()
)
cMsdpPeerRPFFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerRPFFailures.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerRPFFailures.setDescription("The number of SA messages received from this peer which failed the Peer-RPF check. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerInSAs_Type = Counter32
_CMsdpPeerInSAs_Object = MibTableColumn
cMsdpPeerInSAs = _CMsdpPeerInSAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 5),
    _CMsdpPeerInSAs_Type()
)
cMsdpPeerInSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInSAs.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerInSAs.setDescription("The number of MSDP SA messages received on this connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerOutSAs_Type = Counter32
_CMsdpPeerOutSAs_Object = MibTableColumn
cMsdpPeerOutSAs = _CMsdpPeerOutSAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 6),
    _CMsdpPeerOutSAs_Type()
)
cMsdpPeerOutSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerOutSAs.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerOutSAs.setDescription("The number of MSDP SA messages transmitted on this connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerInSARequests_Type = Counter32
_CMsdpPeerInSARequests_Object = MibTableColumn
cMsdpPeerInSARequests = _CMsdpPeerInSARequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 7),
    _CMsdpPeerInSARequests_Type()
)
cMsdpPeerInSARequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInSARequests.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerInSARequests.setDescription("The number of MSDP SA-Request messages received on this connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerOutSARequests_Type = Counter32
_CMsdpPeerOutSARequests_Object = MibTableColumn
cMsdpPeerOutSARequests = _CMsdpPeerOutSARequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 8),
    _CMsdpPeerOutSARequests_Type()
)
cMsdpPeerOutSARequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerOutSARequests.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerOutSARequests.setDescription("The number of MSDP SA-Request messages transmitted on this connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerInSAResponses_Type = Counter32
_CMsdpPeerInSAResponses_Object = MibTableColumn
cMsdpPeerInSAResponses = _CMsdpPeerInSAResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 9),
    _CMsdpPeerInSAResponses_Type()
)
cMsdpPeerInSAResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInSAResponses.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpPeerInSAResponses.setDescription("The number of MSDP SA-Response messages received on this connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerOutSAResponses_Type = Counter32
_CMsdpPeerOutSAResponses_Object = MibTableColumn
cMsdpPeerOutSAResponses = _CMsdpPeerOutSAResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 10),
    _CMsdpPeerOutSAResponses_Type()
)
cMsdpPeerOutSAResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerOutSAResponses.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpPeerOutSAResponses.setDescription("The number of MSDP SA Response messages transmitted on this TCP connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerInControlMessages_Type = Counter32
_CMsdpPeerInControlMessages_Object = MibTableColumn
cMsdpPeerInControlMessages = _CMsdpPeerInControlMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 11),
    _CMsdpPeerInControlMessages_Type()
)
cMsdpPeerInControlMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInControlMessages.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerInControlMessages.setDescription("The total number of MSDP messages, excluding encapsulated data packets, received on this TCP connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerOutControlMessages_Type = Counter32
_CMsdpPeerOutControlMessages_Object = MibTableColumn
cMsdpPeerOutControlMessages = _CMsdpPeerOutControlMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 12),
    _CMsdpPeerOutControlMessages_Type()
)
cMsdpPeerOutControlMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerOutControlMessages.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerOutControlMessages.setDescription("The total number of MSDP messages, excluding encapsulated data packets, transmitted on this TCP connection. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerInDataPackets_Type = Counter32
_CMsdpPeerInDataPackets_Object = MibTableColumn
cMsdpPeerInDataPackets = _CMsdpPeerInDataPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 13),
    _CMsdpPeerInDataPackets_Type()
)
cMsdpPeerInDataPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInDataPackets.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerInDataPackets.setDescription("The total number of encapsulated data packets received from this peer. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerOutDataPackets_Type = Counter32
_CMsdpPeerOutDataPackets_Object = MibTableColumn
cMsdpPeerOutDataPackets = _CMsdpPeerOutDataPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 14),
    _CMsdpPeerOutDataPackets_Type()
)
cMsdpPeerOutDataPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerOutDataPackets.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerOutDataPackets.setDescription("The total number of encapsulated data packets sent to this peer. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cMsdpPeerDiscontinuityTime.")
_CMsdpPeerFsmEstablishedTransitions_Type = Counter32
_CMsdpPeerFsmEstablishedTransitions_Object = MibTableColumn
cMsdpPeerFsmEstablishedTransitions = _CMsdpPeerFsmEstablishedTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 15),
    _CMsdpPeerFsmEstablishedTransitions_Type()
)
cMsdpPeerFsmEstablishedTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerFsmEstablishedTransitions.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerFsmEstablishedTransitions.setReference("RFC 3618 section 11")
if mibBuilder.loadTexts:
    cMsdpPeerFsmEstablishedTransitions.setDescription("The total number of times the MSDP FSM transitioned into the ESTABLISHED state.")
_CMsdpPeerFsmEstablishedTime_Type = TimeStamp
_CMsdpPeerFsmEstablishedTime_Object = MibTableColumn
cMsdpPeerFsmEstablishedTime = _CMsdpPeerFsmEstablishedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 16),
    _CMsdpPeerFsmEstablishedTime_Type()
)
cMsdpPeerFsmEstablishedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerFsmEstablishedTime.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerFsmEstablishedTime.setReference("RFC 3618 section 11")
if mibBuilder.loadTexts:
    cMsdpPeerFsmEstablishedTime.setDescription("This timestamp is set to the value of sysUpTime when a peer transitions into or out of the ESTABLISHED state. It is set to zero when the MSDP speaker is booted.")
_CMsdpPeerInMessageTime_Type = TimeStamp
_CMsdpPeerInMessageTime_Object = MibTableColumn
cMsdpPeerInMessageTime = _CMsdpPeerInMessageTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 17),
    _CMsdpPeerInMessageTime_Type()
)
cMsdpPeerInMessageTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInMessageTime.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerInMessageTime.setDescription("The sysUpTime value when the last MSDP message was received from the peer. It is set to zero when the MSDP speaker is booted.")
_CMsdpPeerLocalAddress_Type = IpAddress
_CMsdpPeerLocalAddress_Object = MibTableColumn
cMsdpPeerLocalAddress = _CMsdpPeerLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 18),
    _CMsdpPeerLocalAddress_Type()
)
cMsdpPeerLocalAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerLocalAddress.setDescription("The local IP address used for this entry's MSDP TCP connection.")


class _CMsdpPeerConnectRetryInterval_Type(Integer32):
    """Custom type cMsdpPeerConnectRetryInterval based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CMsdpPeerConnectRetryInterval_Type.__name__ = "Integer32"
_CMsdpPeerConnectRetryInterval_Object = MibTableColumn
cMsdpPeerConnectRetryInterval = _CMsdpPeerConnectRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 20),
    _CMsdpPeerConnectRetryInterval_Type()
)
cMsdpPeerConnectRetryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerConnectRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerConnectRetryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cMsdpPeerConnectRetryInterval.setReference("RFC 3618 section 5.6")
if mibBuilder.loadTexts:
    cMsdpPeerConnectRetryInterval.setDescription("Time interval in seconds for the [ConnectRetry-period] for this peer.")


class _CMsdpPeerHoldTimeConfigured_Type(Integer32):
    """Custom type cMsdpPeerHoldTimeConfigured based on Integer32"""
    defaultValue = 75

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(3, 65535),
    )


_CMsdpPeerHoldTimeConfigured_Type.__name__ = "Integer32"
_CMsdpPeerHoldTimeConfigured_Object = MibTableColumn
cMsdpPeerHoldTimeConfigured = _CMsdpPeerHoldTimeConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 21),
    _CMsdpPeerHoldTimeConfigured_Type()
)
cMsdpPeerHoldTimeConfigured.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerHoldTimeConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerHoldTimeConfigured.setUnits("seconds")
if mibBuilder.loadTexts:
    cMsdpPeerHoldTimeConfigured.setReference("RFC 3618 section 5.4")
if mibBuilder.loadTexts:
    cMsdpPeerHoldTimeConfigured.setDescription("Time interval in seconds for the [HoldTime-Period] configured for this MSDP speaker with this peer. If the value of this object is zero (0), the MSDP connection is never torn down due to the absence of messages from the peer.")


class _CMsdpPeerKeepAliveConfigured_Type(Integer32):
    """Custom type cMsdpPeerKeepAliveConfigured based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 21845),
    )


_CMsdpPeerKeepAliveConfigured_Type.__name__ = "Integer32"
_CMsdpPeerKeepAliveConfigured_Object = MibTableColumn
cMsdpPeerKeepAliveConfigured = _CMsdpPeerKeepAliveConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 22),
    _CMsdpPeerKeepAliveConfigured_Type()
)
cMsdpPeerKeepAliveConfigured.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerKeepAliveConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerKeepAliveConfigured.setUnits("seconds")
if mibBuilder.loadTexts:
    cMsdpPeerKeepAliveConfigured.setReference("RFC 3618 section 5.5")
if mibBuilder.loadTexts:
    cMsdpPeerKeepAliveConfigured.setDescription("Time interval in seconds for the [KeepAlive-Period] configured for this MSDP speaker with this peer. If the value of this object is zero (0), no periodic KEEPALIVE messages are sent to the peer after the MSDP connection has been established.")


class _CMsdpPeerDataTtl_Type(Integer32):
    """Custom type cMsdpPeerDataTtl based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CMsdpPeerDataTtl_Type.__name__ = "Integer32"
_CMsdpPeerDataTtl_Object = MibTableColumn
cMsdpPeerDataTtl = _CMsdpPeerDataTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 23),
    _CMsdpPeerDataTtl_Type()
)
cMsdpPeerDataTtl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerDataTtl.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerDataTtl.setDescription("The minimum TTL a packet is required to have before it may be forwarded using SA encapsulation to this peer.")
_CMsdpPeerProcessRequestsFrom_Type = TruthValue
_CMsdpPeerProcessRequestsFrom_Object = MibTableColumn
cMsdpPeerProcessRequestsFrom = _CMsdpPeerProcessRequestsFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 24),
    _CMsdpPeerProcessRequestsFrom_Type()
)
cMsdpPeerProcessRequestsFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerProcessRequestsFrom.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpPeerProcessRequestsFrom.setDescription("This object indicates whether or not to process MSDP SA Request messages from this peer. If True(1), MSDP SA Request messages from this peer are processed and replied to (if appropriate) with SA Response messages. If False(2), MSDP SA Request messages from this peer are silently ignored. It defaults to False when cMsdpCacheLifetime is 0 and True when cMsdpCacheLifetime is non-0. This object is deprecated because MSDP SA Requests were removed from the MSDP specification.")
_CMsdpPeerStatus_Type = RowStatus
_CMsdpPeerStatus_Object = MibTableColumn
cMsdpPeerStatus = _CMsdpPeerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 25),
    _CMsdpPeerStatus_Type()
)
cMsdpPeerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerStatus.setReference("RFC 3618 section 11.1")
if mibBuilder.loadTexts:
    cMsdpPeerStatus.setDescription("The RowStatus object by which peers can be added and deleted. A transition to 'active' will cause the MSDP 'Enable MSDP peering with P' Event to be generated. A transition out of the 'active' state will cause the MSDP 'Disable MSDP peering with P' Event to be generated. Care should be used in providing write access to this object without adequate authentication. cMsdpPeerRemoteAddress is the only variable that must be set to a valid value before the row can be activated. Since this is the table's INDEX, a row can be activated by simply setting the cMsdpPeerStatus variable. It is possible to modify other columns in the same conceptual row when the status value is active(1).")


class _CMsdpPeerRemotePort_Type(Integer32):
    """Custom type cMsdpPeerRemotePort based on Integer32"""
    defaultValue = 639

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CMsdpPeerRemotePort_Type.__name__ = "Integer32"
_CMsdpPeerRemotePort_Object = MibTableColumn
cMsdpPeerRemotePort = _CMsdpPeerRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 26),
    _CMsdpPeerRemotePort_Type()
)
cMsdpPeerRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerRemotePort.setDescription("The remote port for the TCP connection between the MSDP peers.")


class _CMsdpPeerLocalPort_Type(Integer32):
    """Custom type cMsdpPeerLocalPort based on Integer32"""
    defaultValue = 639

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CMsdpPeerLocalPort_Type.__name__ = "Integer32"
_CMsdpPeerLocalPort_Object = MibTableColumn
cMsdpPeerLocalPort = _CMsdpPeerLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 27),
    _CMsdpPeerLocalPort_Type()
)
cMsdpPeerLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerLocalPort.setDescription("The local port for the TCP connection between the MSDP peers.")


class _CMsdpPeerEncapsulationType_Type(Integer32):
    """Custom type cMsdpPeerEncapsulationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("tcp", 1))
    )


_CMsdpPeerEncapsulationType_Type.__name__ = "Integer32"
_CMsdpPeerEncapsulationType_Object = MibTableColumn
cMsdpPeerEncapsulationType = _CMsdpPeerEncapsulationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 29),
    _CMsdpPeerEncapsulationType_Type()
)
cMsdpPeerEncapsulationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpPeerEncapsulationType.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerEncapsulationType.setDescription("The encapsulation in use when encapsulating data in SA messages to this peer.")
_CMsdpPeerConnectionAttempts_Type = Counter32
_CMsdpPeerConnectionAttempts_Object = MibTableColumn
cMsdpPeerConnectionAttempts = _CMsdpPeerConnectionAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 30),
    _CMsdpPeerConnectionAttempts_Type()
)
cMsdpPeerConnectionAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerConnectionAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerConnectionAttempts.setDescription("The number of times the state machine has transitioned from INACTIVE to CONNECTING.")
_CMsdpPeerInNotifications_Type = Counter32
_CMsdpPeerInNotifications_Object = MibTableColumn
cMsdpPeerInNotifications = _CMsdpPeerInNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 31),
    _CMsdpPeerInNotifications_Type()
)
cMsdpPeerInNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerInNotifications.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpPeerInNotifications.setDescription("The number of MSDP Notification messages received from this peer. This object is deprecated because MSDP Notifications have been removed from the spec.")
_CMsdpPeerOutNotifications_Type = Counter32
_CMsdpPeerOutNotifications_Object = MibTableColumn
cMsdpPeerOutNotifications = _CMsdpPeerOutNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 32),
    _CMsdpPeerOutNotifications_Type()
)
cMsdpPeerOutNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerOutNotifications.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpPeerOutNotifications.setDescription("The number of MSDP Notification messages transmitted to this peer. This object is deprecated because MSDP Notifications have been removed from the spec.")


class _CMsdpPeerLastError_Type(OctetString):
    """Custom type cMsdpPeerLastError based on OctetString"""
    defaultHexValue = "0000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CMsdpPeerLastError_Type.__name__ = "OctetString"
_CMsdpPeerLastError_Object = MibTableColumn
cMsdpPeerLastError = _CMsdpPeerLastError_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 33),
    _CMsdpPeerLastError_Type()
)
cMsdpPeerLastError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerLastError.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpPeerLastError.setDescription("The last error code and subcode received via Notification from this peer. If no error has occurred, this field is zero. Otherwise, the first byte of this two byte OCTET STRING contains the O-bit and error code, and the second byte contains the subcode. This object is deprecated because MSDP Notifications have been removed from the spec.")
_CMsdpPeerDiscontinuityTime_Type = TimeStamp
_CMsdpPeerDiscontinuityTime_Object = MibTableColumn
cMsdpPeerDiscontinuityTime = _CMsdpPeerDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 5, 1, 34),
    _CMsdpPeerDiscontinuityTime_Type()
)
cMsdpPeerDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpPeerDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpPeerDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which one or more of this entry's counters suffered a discontinuity. See the DESCRIPTION of each object to see if it is expected to have discontinuities. These discontinuities may occur at peer connection establishment. If no such discontinuities have occurred since the last reinitialization of the local management subsystem, then this object contains a zero value.")
_CMsdpSACacheTable_Object = MibTable
cMsdpSACacheTable = _CMsdpSACacheTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cMsdpSACacheTable.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheTable.setDescription("The (conceptual) table listing the MSDP SA advertisements currently in the MSDP speaker's cache.")
_CMsdpSACacheEntry_Object = MibTableRow
cMsdpSACacheEntry = _CMsdpSACacheEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1)
)
cMsdpSACacheEntry.setIndexNames(
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpSACacheGroupAddr"),
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpSACacheSourceAddr"),
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpSACacheOriginRP"),
)
if mibBuilder.loadTexts:
    cMsdpSACacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheEntry.setDescription("An entry (conceptual row) representing an MSDP SA advertisement. The INDEX to this table includes cMsdpSACacheOriginRP for diagnosing incorrect MSDP advertisements; normally a Group and Source pair would be unique. Row creation is not permitted; msdpSACacheStatus may only be used to delete rows from this table.")
_CMsdpSACacheGroupAddr_Type = IpAddress
_CMsdpSACacheGroupAddr_Object = MibTableColumn
cMsdpSACacheGroupAddr = _CMsdpSACacheGroupAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 1),
    _CMsdpSACacheGroupAddr_Type()
)
cMsdpSACacheGroupAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpSACacheGroupAddr.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheGroupAddr.setDescription("The group address of the SA Cache entry.")
_CMsdpSACacheSourceAddr_Type = IpAddress
_CMsdpSACacheSourceAddr_Object = MibTableColumn
cMsdpSACacheSourceAddr = _CMsdpSACacheSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 2),
    _CMsdpSACacheSourceAddr_Type()
)
cMsdpSACacheSourceAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpSACacheSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheSourceAddr.setDescription("The source address of the SA Cache entry.")
_CMsdpSACacheOriginRP_Type = IpAddress
_CMsdpSACacheOriginRP_Object = MibTableColumn
cMsdpSACacheOriginRP = _CMsdpSACacheOriginRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 3),
    _CMsdpSACacheOriginRP_Type()
)
cMsdpSACacheOriginRP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpSACacheOriginRP.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheOriginRP.setDescription("The RP of the SA Cache entry. This field is in the INDEX in order to catch multiple RP's advertising the same source and group.")
_CMsdpSACachePeerLearnedFrom_Type = IpAddress
_CMsdpSACachePeerLearnedFrom_Object = MibTableColumn
cMsdpSACachePeerLearnedFrom = _CMsdpSACachePeerLearnedFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 4),
    _CMsdpSACachePeerLearnedFrom_Type()
)
cMsdpSACachePeerLearnedFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpSACachePeerLearnedFrom.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACachePeerLearnedFrom.setDescription("The peer from which this SA Cache entry was last accepted. This address must correspond to the cMsdpPeerRemoteAddress value for a row in the MSDP Peer Table. This should be 0.0.0.0 on the router that originated the entry.")
_CMsdpSACacheRPFPeer_Type = IpAddress
_CMsdpSACacheRPFPeer_Object = MibTableColumn
cMsdpSACacheRPFPeer = _CMsdpSACacheRPFPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 5),
    _CMsdpSACacheRPFPeer_Type()
)
cMsdpSACacheRPFPeer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpSACacheRPFPeer.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheRPFPeer.setDescription("The peer from which an SA message corresponding to this cache entry would be accepted (i.e. the RPF peer for cMsdpSACacheOriginRP). This may be different than cMsdpSACachePeerLearnedFrom if this entry was created by an MSDP SA-Response. This address must correspond to the cMsdpPeerRemoteAddress value for a row in the MSDP Peer Table, or may be 0.0.0.0 if no RPF peer exists.")
_CMsdpSACacheInSAs_Type = Counter32
_CMsdpSACacheInSAs_Object = MibTableColumn
cMsdpSACacheInSAs = _CMsdpSACacheInSAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 6),
    _CMsdpSACacheInSAs_Type()
)
cMsdpSACacheInSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpSACacheInSAs.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheInSAs.setDescription("The number of MSDP SA messages received relevant to this cache entry. This object must be initialized to zero when creating a cache entry.")
_CMsdpSACacheInDataPackets_Type = Counter32
_CMsdpSACacheInDataPackets_Object = MibTableColumn
cMsdpSACacheInDataPackets = _CMsdpSACacheInDataPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 7),
    _CMsdpSACacheInDataPackets_Type()
)
cMsdpSACacheInDataPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpSACacheInDataPackets.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheInDataPackets.setDescription("The number of MSDP encapsulated data packets received relevant to this cache entry. This object must be initialized to zero when creating a cache entry.")
_CMsdpSACacheUpTime_Type = TimeTicks
_CMsdpSACacheUpTime_Object = MibTableColumn
cMsdpSACacheUpTime = _CMsdpSACacheUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 8),
    _CMsdpSACacheUpTime_Type()
)
cMsdpSACacheUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpSACacheUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheUpTime.setDescription("The time since this entry was first placed in the SA cache. The first epoch is the time that the entry was first placed in the SA cache, and the second epoch is the current time.")
_CMsdpSACacheExpiryTime_Type = TimeTicks
_CMsdpSACacheExpiryTime_Object = MibTableColumn
cMsdpSACacheExpiryTime = _CMsdpSACacheExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 9),
    _CMsdpSACacheExpiryTime_Type()
)
cMsdpSACacheExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cMsdpSACacheExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheExpiryTime.setDescription("The time remaining before this entry will expire from the SA cache. The first epoch is now, and the second epoch is the time that the entry will expire.")
_CMsdpSACacheStatus_Type = RowStatus
_CMsdpSACacheStatus_Object = MibTableColumn
cMsdpSACacheStatus = _CMsdpSACacheStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 6, 1, 10),
    _CMsdpSACacheStatus_Type()
)
cMsdpSACacheStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMsdpSACacheStatus.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpSACacheStatus.setDescription("The status of this row in the table. The only allowable actions are to retrieve the status, which will be `active', or to set the status to `destroy' in order to remove this entry from the cache. Row creation is not permitted. No columnar objects are writable, so there are none that may be changed while the status value is active(1). ")
_CMsdpMIBConformance_ObjectIdentity = ObjectIdentity
cMsdpMIBConformance = _CMsdpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8)
)
_CMsdpMIBCompliances_ObjectIdentity = ObjectIdentity
cMsdpMIBCompliances = _CMsdpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 1)
)
_CMsdpMIBGroups_ObjectIdentity = ObjectIdentity
cMsdpMIBGroups = _CMsdpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2)
)
_CMsdpRPAddress_Type = IpAddress
_CMsdpRPAddress_Object = MibScalar
cMsdpRPAddress = _CMsdpRPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 11),
    _CMsdpRPAddress_Type()
)
cMsdpRPAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cMsdpRPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpRPAddress.setDescription("The RP address used when sourcing MSDP SA messages. May be 0.0.0.0 on non-RP's. Changes to this object should be stored to non-volatile memory.")
_CMsdpMeshGroupTable_Object = MibTable
cMsdpMeshGroupTable = _CMsdpMeshGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 12)
)
if mibBuilder.loadTexts:
    cMsdpMeshGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMeshGroupTable.setDescription("The (conceptual) table listing MSDP Mesh Group configuration.")
_CMsdpMeshGroupEntry_Object = MibTableRow
cMsdpMeshGroupEntry = _CMsdpMeshGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 12, 1)
)
cMsdpMeshGroupEntry.setIndexNames(
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpMeshGroupName"),
    (0, "CISCO-IETF-MSDP-MIB", "cMsdpMeshGroupPeerAddress"),
)
if mibBuilder.loadTexts:
    cMsdpMeshGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMeshGroupEntry.setDescription("An entry (conceptual row) repesenting a peer in an MSDP Mesh Group. If row creation is supported, dynamically added rows are added to the system's stable configuration (corresponding to a StorageType value of nonVolatile). ")


class _CMsdpMeshGroupName_Type(DisplayString):
    """Custom type cMsdpMeshGroupName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CMsdpMeshGroupName_Type.__name__ = "DisplayString"
_CMsdpMeshGroupName_Object = MibTableColumn
cMsdpMeshGroupName = _CMsdpMeshGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 12, 1, 1),
    _CMsdpMeshGroupName_Type()
)
cMsdpMeshGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpMeshGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMeshGroupName.setDescription("The name of the mesh group.")
_CMsdpMeshGroupPeerAddress_Type = IpAddress
_CMsdpMeshGroupPeerAddress_Object = MibTableColumn
cMsdpMeshGroupPeerAddress = _CMsdpMeshGroupPeerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 12, 1, 2),
    _CMsdpMeshGroupPeerAddress_Type()
)
cMsdpMeshGroupPeerAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cMsdpMeshGroupPeerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMeshGroupPeerAddress.setDescription("A peer address that is a member of the mesh group with name cMsdpMeshGroupName. The cMsdpMeshGroupPeerAddress must match a row in the cMsdpPeerTable.")
_CMsdpMeshGroupStatus_Type = RowStatus
_CMsdpMeshGroupStatus_Object = MibTableColumn
cMsdpMeshGroupStatus = _CMsdpMeshGroupStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 12, 1, 3),
    _CMsdpMeshGroupStatus_Type()
)
cMsdpMeshGroupStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cMsdpMeshGroupStatus.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMeshGroupStatus.setDescription("This entry's status, by which new entries may be added to the table and old entries deleted. cMsdpMeshGroupName and cMsdpMeshGroupPeerAddress must be set to valid values before the row can be activated. Since these are the table's INDEX, a row can be activated by simply setting the cMsdpMeshGroupStatus variable. It is not possible to modify other columns in the same conceptual row when the status value is active(1), because there only other objects in the row are part of the INDEX. Changing one of these changes the row, so an old row must be deleted and a new one created. ")

# Managed Objects groups

cMsdpMIBGlobalsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 1)
)
cMsdpMIBGlobalsGroup.setObjects(
    ("CISCO-IETF-MSDP-MIB", "cMsdpEnabled")
)
if mibBuilder.loadTexts:
    cMsdpMIBGlobalsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMIBGlobalsGroup.setDescription("A collection of objects providing information on global MSDP state.")

cMsdpMIBPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 2)
)
cMsdpMIBPeerGroup.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpPeerRPFFailures"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerState"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInSAs"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutSAs"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInSARequests"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutSARequests"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInSAResponses"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutSAResponses"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInNotifications"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutNotifications"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInControlMessages"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutControlMessages"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerFsmEstablishedTransitions"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerFsmEstablishedTime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerLocalAddress"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerRemotePort"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerLocalPort"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerConnectRetryInterval"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerHoldTimeConfigured"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerKeepAliveConfigured"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInMessageTime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerProcessRequestsFrom"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerConnectionAttempts"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerLastError"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerStatus"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    cMsdpMIBPeerGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpMIBPeerGroup.setDescription("A collection of objects for managing MSDP peers. This group is deprecated in favor of cMsdpMIBPeerGroup2 because it contains objects for managing aspects of MSDP that were removed before it was published as an RFC.")

cMsdpMIBEncapsulationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 3)
)
cMsdpMIBEncapsulationGroup.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpPeerInDataPackets"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutDataPackets"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerDataTtl"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerEncapsulationType"))
)
if mibBuilder.loadTexts:
    cMsdpMIBEncapsulationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMIBEncapsulationGroup.setDescription("A collection of objects for managing encapsulations if the MSDP encapsulation interfaces are not given interface indices.")

cMsdpMIBSACacheGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 4)
)
cMsdpMIBSACacheGroup.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpCacheLifetime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpNumSACacheEntries"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACachePeerLearnedFrom"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACacheRPFPeer"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACacheInSAs"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACacheInDataPackets"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACacheUpTime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACacheExpiryTime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpSACacheStatus"))
)
if mibBuilder.loadTexts:
    cMsdpMIBSACacheGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMIBSACacheGroup.setDescription("A collection of objects for managing MSDP SA cache entries.")

cMsdpMIBRequestsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 6)
)
cMsdpMIBRequestsGroup.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpRequestsPeer"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpRequestsStatus"))
)
if mibBuilder.loadTexts:
    cMsdpMIBRequestsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cMsdpMIBRequestsGroup.setDescription("A collection of objects for managing MSDP Request transmission. This group is deprecated because Requests were removed from MSDP before its publication as RFC.")

cMsdpMIBRPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 7)
)
cMsdpMIBRPGroup.setObjects(
    ("CISCO-IETF-MSDP-MIB", "cMsdpRPAddress")
)
if mibBuilder.loadTexts:
    cMsdpMIBRPGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMIBRPGroup.setDescription("A collection of objects for MSDP speakers that source MSDP messages.")

cMsdpMIBMeshGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 8)
)
cMsdpMIBMeshGroupGroup.setObjects(
    ("CISCO-IETF-MSDP-MIB", "cMsdpMeshGroupStatus")
)
if mibBuilder.loadTexts:
    cMsdpMIBMeshGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMIBMeshGroupGroup.setDescription("A collection of objects for MSDP speakers that can participate in MSDP mesh groups.")

cMsdpMIBPeerGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 9)
)
cMsdpMIBPeerGroup2.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpPeerRPFFailures"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerState"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInSAs"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutSAs"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInSARequests"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutSARequests"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInControlMessages"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerOutControlMessages"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerFsmEstablishedTransitions"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerFsmEstablishedTime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerLocalAddress"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerRemotePort"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerLocalPort"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerConnectRetryInterval"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerHoldTimeConfigured"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerKeepAliveConfigured"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerInMessageTime"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerConnectionAttempts"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerStatus"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpPeerDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    cMsdpMIBPeerGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cMsdpMIBPeerGroup2.setDescription("A collection of objects for managing MSDP peers.")


# Notification objects

cMsdpEstablished = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 0, 1)
)
cMsdpEstablished.setObjects(
    ("CISCO-IETF-MSDP-MIB", "cMsdpPeerFsmEstablishedTransitions")
)
if mibBuilder.loadTexts:
    cMsdpEstablished.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMsdpEstablished.setDescription("The MSDP Established event is generated when the MSDP FSM enters the ESTABLISHED state.")

cMsdpBackwardTransition = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 0, 2)
)
cMsdpBackwardTransition.setObjects(
    ("CISCO-IETF-MSDP-MIB", "cMsdpPeerState")
)
if mibBuilder.loadTexts:
    cMsdpBackwardTransition.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMsdpBackwardTransition.setDescription("The MSDPBackwardTransition Event is generated when the MSDP FSM moves from a higher numbered state to a lower numbered state.")


# Notifications groups

cMsdpMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 2, 5)
)
cMsdpMIBNotificationGroup.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpEstablished"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpBackwardTransition"))
)
if mibBuilder.loadTexts:
    cMsdpMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMsdpMIBNotificationGroup.setDescription("A collection of notifications for signaling changes in MSDP peer relationships.")


# Agent capabilities


# Module compliance

cMsdpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 1, 1)
)
cMsdpMIBCompliance.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpMIBGlobalsGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBPeerGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBNotificationGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBEncapsulationGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBSACacheGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBRequestsGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBRPGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBMeshGroupGroup"))
)
if mibBuilder.loadTexts:
    cMsdpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cMsdpMIBCompliance.setDescription("The compliance statement for entities which implement a pre- RFC version of MSDP. This statement is deprecated because it includes objects used for managing/monitoring aspects of MSDP that were removed before it was published as an RFC.")

cMsdpMIBFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 1, 2)
)
cMsdpMIBFullCompliance.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpMIBGlobalsGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBPeerGroup2"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBSACacheGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBEncapsulationGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBRPGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBMeshGroupGroup"))
)
if mibBuilder.loadTexts:
    cMsdpMIBFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMsdpMIBFullCompliance.setDescription("The compliance statement for entities which implement MSDP (RFC3618).")

cMsdpMIBReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 130, 1, 1, 8, 1, 3)
)
cMsdpMIBReadOnlyCompliance.setObjects(
      *(("CISCO-IETF-MSDP-MIB", "cMsdpMIBGlobalsGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBPeerGroup2"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBSACacheGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBEncapsulationGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBRPGroup"),
        ("CISCO-IETF-MSDP-MIB", "cMsdpMIBMeshGroupGroup"))
)
if mibBuilder.loadTexts:
    cMsdpMIBReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cMsdpMIBReadOnlyCompliance.setDescription("The compliance statement for entities which implement MSDP (RFC3618), but do not permit configuration (or only permit partial configuration) via SNMP.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-MSDP-MIB",
    **{"ciscoIetfMsdpMIB": ciscoIetfMsdpMIB,
       "cMsdpMIBobjects": cMsdpMIBobjects,
       "cMsdp": cMsdp,
       "cMsdpTraps": cMsdpTraps,
       "cMsdpEstablished": cMsdpEstablished,
       "cMsdpBackwardTransition": cMsdpBackwardTransition,
       "cMsdpEnabled": cMsdpEnabled,
       "cMsdpCacheLifetime": cMsdpCacheLifetime,
       "cMsdpNumSACacheEntries": cMsdpNumSACacheEntries,
       "cMsdpRequestsTable": cMsdpRequestsTable,
       "cMsdpRequestsEntry": cMsdpRequestsEntry,
       "cMsdpRequestsGroupAddress": cMsdpRequestsGroupAddress,
       "cMsdpRequestsGroupMask": cMsdpRequestsGroupMask,
       "cMsdpRequestsPeer": cMsdpRequestsPeer,
       "cMsdpRequestsStatus": cMsdpRequestsStatus,
       "cMsdpPeerTable": cMsdpPeerTable,
       "cMsdpPeerEntry": cMsdpPeerEntry,
       "cMsdpPeerRemoteAddress": cMsdpPeerRemoteAddress,
       "cMsdpPeerState": cMsdpPeerState,
       "cMsdpPeerRPFFailures": cMsdpPeerRPFFailures,
       "cMsdpPeerInSAs": cMsdpPeerInSAs,
       "cMsdpPeerOutSAs": cMsdpPeerOutSAs,
       "cMsdpPeerInSARequests": cMsdpPeerInSARequests,
       "cMsdpPeerOutSARequests": cMsdpPeerOutSARequests,
       "cMsdpPeerInSAResponses": cMsdpPeerInSAResponses,
       "cMsdpPeerOutSAResponses": cMsdpPeerOutSAResponses,
       "cMsdpPeerInControlMessages": cMsdpPeerInControlMessages,
       "cMsdpPeerOutControlMessages": cMsdpPeerOutControlMessages,
       "cMsdpPeerInDataPackets": cMsdpPeerInDataPackets,
       "cMsdpPeerOutDataPackets": cMsdpPeerOutDataPackets,
       "cMsdpPeerFsmEstablishedTransitions": cMsdpPeerFsmEstablishedTransitions,
       "cMsdpPeerFsmEstablishedTime": cMsdpPeerFsmEstablishedTime,
       "cMsdpPeerInMessageTime": cMsdpPeerInMessageTime,
       "cMsdpPeerLocalAddress": cMsdpPeerLocalAddress,
       "cMsdpPeerConnectRetryInterval": cMsdpPeerConnectRetryInterval,
       "cMsdpPeerHoldTimeConfigured": cMsdpPeerHoldTimeConfigured,
       "cMsdpPeerKeepAliveConfigured": cMsdpPeerKeepAliveConfigured,
       "cMsdpPeerDataTtl": cMsdpPeerDataTtl,
       "cMsdpPeerProcessRequestsFrom": cMsdpPeerProcessRequestsFrom,
       "cMsdpPeerStatus": cMsdpPeerStatus,
       "cMsdpPeerRemotePort": cMsdpPeerRemotePort,
       "cMsdpPeerLocalPort": cMsdpPeerLocalPort,
       "cMsdpPeerEncapsulationType": cMsdpPeerEncapsulationType,
       "cMsdpPeerConnectionAttempts": cMsdpPeerConnectionAttempts,
       "cMsdpPeerInNotifications": cMsdpPeerInNotifications,
       "cMsdpPeerOutNotifications": cMsdpPeerOutNotifications,
       "cMsdpPeerLastError": cMsdpPeerLastError,
       "cMsdpPeerDiscontinuityTime": cMsdpPeerDiscontinuityTime,
       "cMsdpSACacheTable": cMsdpSACacheTable,
       "cMsdpSACacheEntry": cMsdpSACacheEntry,
       "cMsdpSACacheGroupAddr": cMsdpSACacheGroupAddr,
       "cMsdpSACacheSourceAddr": cMsdpSACacheSourceAddr,
       "cMsdpSACacheOriginRP": cMsdpSACacheOriginRP,
       "cMsdpSACachePeerLearnedFrom": cMsdpSACachePeerLearnedFrom,
       "cMsdpSACacheRPFPeer": cMsdpSACacheRPFPeer,
       "cMsdpSACacheInSAs": cMsdpSACacheInSAs,
       "cMsdpSACacheInDataPackets": cMsdpSACacheInDataPackets,
       "cMsdpSACacheUpTime": cMsdpSACacheUpTime,
       "cMsdpSACacheExpiryTime": cMsdpSACacheExpiryTime,
       "cMsdpSACacheStatus": cMsdpSACacheStatus,
       "cMsdpMIBConformance": cMsdpMIBConformance,
       "cMsdpMIBCompliances": cMsdpMIBCompliances,
       "cMsdpMIBCompliance": cMsdpMIBCompliance,
       "cMsdpMIBFullCompliance": cMsdpMIBFullCompliance,
       "cMsdpMIBReadOnlyCompliance": cMsdpMIBReadOnlyCompliance,
       "cMsdpMIBGroups": cMsdpMIBGroups,
       "cMsdpMIBGlobalsGroup": cMsdpMIBGlobalsGroup,
       "cMsdpMIBPeerGroup": cMsdpMIBPeerGroup,
       "cMsdpMIBEncapsulationGroup": cMsdpMIBEncapsulationGroup,
       "cMsdpMIBSACacheGroup": cMsdpMIBSACacheGroup,
       "cMsdpMIBNotificationGroup": cMsdpMIBNotificationGroup,
       "cMsdpMIBRequestsGroup": cMsdpMIBRequestsGroup,
       "cMsdpMIBRPGroup": cMsdpMIBRPGroup,
       "cMsdpMIBMeshGroupGroup": cMsdpMIBMeshGroupGroup,
       "cMsdpMIBPeerGroup2": cMsdpMIBPeerGroup2,
       "cMsdpRPAddress": cMsdpRPAddress,
       "cMsdpMeshGroupTable": cMsdpMeshGroupTable,
       "cMsdpMeshGroupEntry": cMsdpMeshGroupEntry,
       "cMsdpMeshGroupName": cMsdpMeshGroupName,
       "cMsdpMeshGroupPeerAddress": cMsdpMeshGroupPeerAddress,
       "cMsdpMeshGroupStatus": cMsdpMeshGroupStatus}
)
