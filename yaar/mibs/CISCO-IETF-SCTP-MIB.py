# SNMP MIB module (CISCO-IETF-SCTP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-SCTP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:16 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

cSctpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75)
)
if mibBuilder.loadTexts:
    cSctpMIB.setRevisions(
        ("2001-08-08 00:00",)
    )
if mibBuilder.loadTexts:
    cSctpMIB.setLastUpdated("200108080000Z")
if mibBuilder.loadTexts:
    cSctpMIB.setOrganization("IETF SIGTRAN Working Group")
if mibBuilder.loadTexts:
    cSctpMIB.setContactInfo(" Maria-Carmen Belinchon-Vergara Jose-Javier Pastor-Balbas Postal: Ericsson Espana S. A. Ombu street 1, 4th floor 28045 Madrid Spain Phones: +34 91 339 3535 +34 91 339 3819 Emails: Maria.C.Belinchon@ericsson.com J.Javier.Pastor@ericsson.com cs-sctp@cisco.com")
if mibBuilder.loadTexts:
    cSctpMIB.setDescription("The MIB module for managing SCTP protocol (RFC 2960).")


# Types definitions


# TEXTUAL-CONVENTIONS



class InetPortNumber(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = " "


# MIB Managed Objects in the order of their OIDs

_CSctpObjects_ObjectIdentity = ObjectIdentity
cSctpObjects = _CSctpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1)
)
_CSctpScalars_ObjectIdentity = ObjectIdentity
cSctpScalars = _CSctpScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1)
)


class _CSctpRtoAlgorithm_Type(Integer32):
    """Custom type cSctpRtoAlgorithm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("vanj", 2))
    )


_CSctpRtoAlgorithm_Type.__name__ = "Integer32"
_CSctpRtoAlgorithm_Object = MibScalar
cSctpRtoAlgorithm = _CSctpRtoAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 1),
    _CSctpRtoAlgorithm_Type()
)
cSctpRtoAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpRtoAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    cSctpRtoAlgorithm.setDescription("The algorithm used to determine the timeout value (T3-rtx) used for re-transmitting unacknowledged chunks.")
_CSctpRtoMin_Type = Unsigned32
_CSctpRtoMin_Object = MibScalar
cSctpRtoMin = _CSctpRtoMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 2),
    _CSctpRtoMin_Type()
)
cSctpRtoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpRtoMin.setStatus("current")
if mibBuilder.loadTexts:
    cSctpRtoMin.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpRtoMin.setDescription("The minimum value permitted by a SCTP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. Minimum recommended value is 1000 milliseconds. Some telephony applications could require less than 1 second, see [SIGAS] for further information.")
_CSctpRtoMax_Type = Unsigned32
_CSctpRtoMax_Object = MibScalar
cSctpRtoMax = _CSctpRtoMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 3),
    _CSctpRtoMax_Type()
)
cSctpRtoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpRtoMax.setStatus("current")
if mibBuilder.loadTexts:
    cSctpRtoMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpRtoMax.setDescription("The maximum value permitted by a SCTP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. Recommended value is 60000 milliseconds.")
_CSctpRtoInitial_Type = Unsigned32
_CSctpRtoInitial_Object = MibScalar
cSctpRtoInitial = _CSctpRtoInitial_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 4),
    _CSctpRtoInitial_Type()
)
cSctpRtoInitial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpRtoInitial.setStatus("current")
if mibBuilder.loadTexts:
    cSctpRtoInitial.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpRtoInitial.setDescription("Initial value for the Retransmission timer. Recommended value is 3000 milliseconds.")
_CSctpMaxAssoc_Type = Unsigned32
_CSctpMaxAssoc_Object = MibScalar
cSctpMaxAssoc = _CSctpMaxAssoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 5),
    _CSctpMaxAssoc_Type()
)
cSctpMaxAssoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpMaxAssoc.setStatus("current")
if mibBuilder.loadTexts:
    cSctpMaxAssoc.setDescription("The limit on the total number of SCTP associations the entitycan support. In entities where the maximum number of associations is dynamic, this object should contain the value -1.")
_CSctpValCookieLife_Type = Unsigned32
_CSctpValCookieLife_Object = MibScalar
cSctpValCookieLife = _CSctpValCookieLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 6),
    _CSctpValCookieLife_Type()
)
cSctpValCookieLife.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpValCookieLife.setStatus("current")
if mibBuilder.loadTexts:
    cSctpValCookieLife.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpValCookieLife.setDescription("Valid cookie life in the 4-way start-up handshake procedure. Recommended value: 60000 milliseconds.")
_CSctpMaxInitRetr_Type = Unsigned32
_CSctpMaxInitRetr_Object = MibScalar
cSctpMaxInitRetr = _CSctpMaxInitRetr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 7),
    _CSctpMaxInitRetr_Type()
)
cSctpMaxInitRetr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpMaxInitRetr.setStatus("current")
if mibBuilder.loadTexts:
    cSctpMaxInitRetr.setDescription("The maximum number of retransmissions at the start-up phase (INIT and COOKIE ECHO chunks). Recommended value: 8 attempts.")
_CSctpCurrEstab_Type = Gauge32
_CSctpCurrEstab_Object = MibScalar
cSctpCurrEstab = _CSctpCurrEstab_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 8),
    _CSctpCurrEstab_Type()
)
cSctpCurrEstab.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpCurrEstab.setStatus("current")
if mibBuilder.loadTexts:
    cSctpCurrEstab.setDescription("The number of SCTP associations for which the current state is either ESTABLISHED, SHUTDOWN-RECEIVED or SHUTDOWN-PENDING.")
_CSctpActiveEstabs_Type = Counter64
_CSctpActiveEstabs_Object = MibScalar
cSctpActiveEstabs = _CSctpActiveEstabs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 9),
    _CSctpActiveEstabs_Type()
)
cSctpActiveEstabs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpActiveEstabs.setStatus("current")
if mibBuilder.loadTexts:
    cSctpActiveEstabs.setDescription("The number of times that SCTP associations have made a direct transition to the ESTABLISHED state from the COOKIE-ECHOED state: COOKIE-ECHOED -> ESTABLISHED. The upper layer has initiated the association attempt.")
_CSctpPassiveEstabs_Type = Counter64
_CSctpPassiveEstabs_Object = MibScalar
cSctpPassiveEstabs = _CSctpPassiveEstabs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 10),
    _CSctpPassiveEstabs_Type()
)
cSctpPassiveEstabs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpPassiveEstabs.setStatus("current")
if mibBuilder.loadTexts:
    cSctpPassiveEstabs.setDescription("The number of times that SCTP associations have made a direct transition to the ESTABLISHED state from the CLOSED state: CLOSED -> ESTABLISHED. The remote endpoint has initiated the association attempt.")
_CSctpAborteds_Type = Counter64
_CSctpAborteds_Object = MibScalar
cSctpAborteds = _CSctpAborteds_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 11),
    _CSctpAborteds_Type()
)
cSctpAborteds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAborteds.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAborteds.setDescription("The number of times that SCTP associations have made a direct transition to the CLOSED state from any state using the primitive 'ABORT': AnyState --Abort--> CLOSED. Ungraceful termination of the association.")
_CSctpShutdowns_Type = Counter64
_CSctpShutdowns_Object = MibScalar
cSctpShutdowns = _CSctpShutdowns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 12),
    _CSctpShutdowns_Type()
)
cSctpShutdowns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpShutdowns.setStatus("current")
if mibBuilder.loadTexts:
    cSctpShutdowns.setDescription("The number of times that SCTP associations have made a direct transition to the CLOSED state from either the SHUTDOWN-SENT state or the SHUTDOWN-ACK-SENT state. Graceful termination of the association.")
_CSctpStatOutOfBlues_Type = Counter64
_CSctpStatOutOfBlues_Object = MibScalar
cSctpStatOutOfBlues = _CSctpStatOutOfBlues_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 13),
    _CSctpStatOutOfBlues_Type()
)
cSctpStatOutOfBlues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatOutOfBlues.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatOutOfBlues.setDescription("Number of out of the blue packets (SCTP packet correctly formed -right checksum- but the receiver is not able to identify the association to which this packet belongs) received by the host.")
_CSctpStatChecksumErrors_Type = Counter64
_CSctpStatChecksumErrors_Object = MibScalar
cSctpStatChecksumErrors = _CSctpStatChecksumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 14),
    _CSctpStatChecksumErrors_Type()
)
cSctpStatChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatChecksumErrors.setDescription("Number of SCTP packets received from the peers with an invalid checksum.")
_CSctpStatSentCtrlChunks_Type = Counter64
_CSctpStatSentCtrlChunks_Object = MibScalar
cSctpStatSentCtrlChunks = _CSctpStatSentCtrlChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 15),
    _CSctpStatSentCtrlChunks_Type()
)
cSctpStatSentCtrlChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatSentCtrlChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatSentCtrlChunks.setDescription("Number of SCTP control chunks sent to the peers (no retransmissions included).")
_CSctpStatSentOrderChunks_Type = Counter64
_CSctpStatSentOrderChunks_Object = MibScalar
cSctpStatSentOrderChunks = _CSctpStatSentOrderChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 16),
    _CSctpStatSentOrderChunks_Type()
)
cSctpStatSentOrderChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatSentOrderChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatSentOrderChunks.setDescription("Number of SCTP ordered data chunks sent to the peers (no retransmissions included).")
_CSctpStatSentUnorderChunks_Type = Counter64
_CSctpStatSentUnorderChunks_Object = MibScalar
cSctpStatSentUnorderChunks = _CSctpStatSentUnorderChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 17),
    _CSctpStatSentUnorderChunks_Type()
)
cSctpStatSentUnorderChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatSentUnorderChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatSentUnorderChunks.setDescription("Number of SCTP unordered chunks (data chunks in which the U bit is set to 1) sent to the peers (no retransmissions included).")
_CSctpStatRecCtrlChunks_Type = Counter64
_CSctpStatRecCtrlChunks_Object = MibScalar
cSctpStatRecCtrlChunks = _CSctpStatRecCtrlChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 18),
    _CSctpStatRecCtrlChunks_Type()
)
cSctpStatRecCtrlChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatRecCtrlChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatRecCtrlChunks.setDescription("Number of SCTP control chunks received from the peers (no duplicated included).")
_CSctpStatRecOrderChunks_Type = Counter64
_CSctpStatRecOrderChunks_Object = MibScalar
cSctpStatRecOrderChunks = _CSctpStatRecOrderChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 19),
    _CSctpStatRecOrderChunks_Type()
)
cSctpStatRecOrderChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatRecOrderChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatRecOrderChunks.setDescription("Number of SCTP ordered data chunks received from the peers (no duplicated included).")
_CSctpStatRecUnorderChunks_Type = Counter64
_CSctpStatRecUnorderChunks_Object = MibScalar
cSctpStatRecUnorderChunks = _CSctpStatRecUnorderChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 20),
    _CSctpStatRecUnorderChunks_Type()
)
cSctpStatRecUnorderChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatRecUnorderChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatRecUnorderChunks.setDescription("Number of SCTP unordered chunks (data chunks in which the U bit is set to 1) received from the peers (no duplicated included).")
_CSctpStatFragmentedUsrMessages_Type = Counter64
_CSctpStatFragmentedUsrMessages_Object = MibScalar
cSctpStatFragmentedUsrMessages = _CSctpStatFragmentedUsrMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 21),
    _CSctpStatFragmentedUsrMessages_Type()
)
cSctpStatFragmentedUsrMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatFragmentedUsrMessages.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatFragmentedUsrMessages.setDescription("Number of user messages that have to be fragmented because of the MTU.")
_CSctpStatReassembledUsrMessages_Type = Counter64
_CSctpStatReassembledUsrMessages_Object = MibScalar
cSctpStatReassembledUsrMessages = _CSctpStatReassembledUsrMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 22),
    _CSctpStatReassembledUsrMessages_Type()
)
cSctpStatReassembledUsrMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatReassembledUsrMessages.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatReassembledUsrMessages.setDescription("Number of user messages reassembled.")
_CSctpStatSentSCTPPacks_Type = Counter64
_CSctpStatSentSCTPPacks_Object = MibScalar
cSctpStatSentSCTPPacks = _CSctpStatSentSCTPPacks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 23),
    _CSctpStatSentSCTPPacks_Type()
)
cSctpStatSentSCTPPacks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatSentSCTPPacks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatSentSCTPPacks.setDescription("Number of SCTP packets received from the peers.")
_CSctpStatRecSCTPPacks_Type = Counter64
_CSctpStatRecSCTPPacks_Object = MibScalar
cSctpStatRecSCTPPacks = _CSctpStatRecSCTPPacks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 1, 24),
    _CSctpStatRecSCTPPacks_Type()
)
cSctpStatRecSCTPPacks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatRecSCTPPacks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatRecSCTPPacks.setDescription("Number of SCTP packets received from the peers.")
_CSctpTables_ObjectIdentity = ObjectIdentity
cSctpTables = _CSctpTables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2)
)
_CSctpAssocTable_Object = MibTable
cSctpAssocTable = _CSctpAssocTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cSctpAssocTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocTable.setDescription("A table containing SCTP association-specific information.")
_CSctpAssocEntry_Object = MibTableRow
cSctpAssocEntry = _CSctpAssocEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1)
)
cSctpAssocEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
)
if mibBuilder.loadTexts:
    cSctpAssocEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocEntry.setDescription("General common variables and statistics for the whole association.")
_CSctpAssocId_Type = Unsigned32
_CSctpAssocId_Object = MibTableColumn
cSctpAssocId = _CSctpAssocId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 1),
    _CSctpAssocId_Type()
)
cSctpAssocId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSctpAssocId.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocId.setDescription("Association Identification. Value identifying the association (typically the Initiate Verification Tag). If the selected AssocID is the Initiate Verification Tag, this value must not be zero.")


class _CSctpAssocRemHostName_Type(OctetString):
    """Custom type cSctpAssocRemHostName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CSctpAssocRemHostName_Type.__name__ = "OctetString"
_CSctpAssocRemHostName_Object = MibTableColumn
cSctpAssocRemHostName = _CSctpAssocRemHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 2),
    _CSctpAssocRemHostName_Type()
)
cSctpAssocRemHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemHostName.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemHostName.setDescription("Peer's DNS name. If no DNS domain name was received at init time (embedded in the INIT or INIT-ACK chunk) from the peer, this entry will be meaningless, therefore it will contain a NULL value. Otherwise, the remote host name received at init time will be stored.")
_CSctpAssocLocalSCTPPort_Type = InetPortNumber
_CSctpAssocLocalSCTPPort_Object = MibTableColumn
cSctpAssocLocalSCTPPort = _CSctpAssocLocalSCTPPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 3),
    _CSctpAssocLocalSCTPPort_Type()
)
cSctpAssocLocalSCTPPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocLocalSCTPPort.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocLocalSCTPPort.setDescription("Local SCTP port number used for this association.")
_CSctpAssocRemSCTPPort_Type = InetPortNumber
_CSctpAssocRemSCTPPort_Object = MibTableColumn
cSctpAssocRemSCTPPort = _CSctpAssocRemSCTPPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 4),
    _CSctpAssocRemSCTPPort_Type()
)
cSctpAssocRemSCTPPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemSCTPPort.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemSCTPPort.setDescription("Remote SCTP port number used for this association.")
_CSctpAssocRemPrimaryAddressType_Type = InetAddressType
_CSctpAssocRemPrimaryAddressType_Object = MibTableColumn
cSctpAssocRemPrimaryAddressType = _CSctpAssocRemPrimaryAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 5),
    _CSctpAssocRemPrimaryAddressType_Type()
)
cSctpAssocRemPrimaryAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemPrimaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemPrimaryAddressType.setDescription("Internet type of primary destination IP address. - unknown (0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address different from IPv4 or IPv6. This value is used in this MIB for error conditions. - ipv4 (1): An IPv4 address as defined by the InetAddressIPv4 textual convention [RFC2851]. - ipv6 (2): An IPv6 address as defined by the InetAddressIPv6 textual convention [RFC2851] This value will be filled in after INIT or INIT ACK messages have been received (when the primary path is selected by SCTP).")
_CSctpAssocRemPrimaryAddress_Type = InetAddress
_CSctpAssocRemPrimaryAddress_Object = MibTableColumn
cSctpAssocRemPrimaryAddress = _CSctpAssocRemPrimaryAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 6),
    _CSctpAssocRemPrimaryAddress_Type()
)
cSctpAssocRemPrimaryAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemPrimaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemPrimaryAddress.setDescription("Primary destination IP address. An InetAddress value is always interpreted within the context of an InetAddressType value. This value will be filled in after INIT or INIT ACK messages have been received (when the primary path is selected by SCTP).")
_CSctpAssocHeartBeatTimer_Type = Unsigned32
_CSctpAssocHeartBeatTimer_Object = MibTableColumn
cSctpAssocHeartBeatTimer = _CSctpAssocHeartBeatTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 8),
    _CSctpAssocHeartBeatTimer_Type()
)
cSctpAssocHeartBeatTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocHeartBeatTimer.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocHeartBeatTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocHeartBeatTimer.setDescription("The current heartbeat time-out. The recommended default value is 30000 milliseconds.")


class _CSctpAssocState_Type(Integer32):
    """Custom type cSctpAssocState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("closed", 1),
          ("cookieWait", 2),
          ("cookieEchoed", 3),
          ("established", 4),
          ("shutdownPending", 5),
          ("shutdownSent", 6),
          ("shutdownReceived", 7),
          ("shutdownAckSent", 8),
          ("deleteTCB", 9))
    )


_CSctpAssocState_Type.__name__ = "Integer32"
_CSctpAssocState_Object = MibTableColumn
cSctpAssocState = _CSctpAssocState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 9),
    _CSctpAssocState_Type()
)
cSctpAssocState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSctpAssocState.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocState.setDescription("The state of this SCTP association. As in TCP, the only value which may be set by a management station is deleteTCB. Accordingly, it is appropriate for an agent to return a 'badValue' response if a management station attempts to set this object to any other value. If a management station sets this object to the value deleteTCB(9), then this has the effect of deleting the TCB (as defined in SCTP) of the corresponding association on the managed node, resulting in immediate termination of the association. As an implementation-specific option, an ABORT chunk may be sent from the managed node to the other SCTP endpoint.")
_CSctpAssocInStreams_Type = Unsigned32
_CSctpAssocInStreams_Object = MibTableColumn
cSctpAssocInStreams = _CSctpAssocInStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 10),
    _CSctpAssocInStreams_Type()
)
cSctpAssocInStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocInStreams.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocInStreams.setDescription("Inbound Streams according to the negotiation at association start up. This parameter has to be read-only by the manager.")
_CSctpAssocOutStreams_Type = Unsigned32
_CSctpAssocOutStreams_Object = MibTableColumn
cSctpAssocOutStreams = _CSctpAssocOutStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 11),
    _CSctpAssocOutStreams_Type()
)
cSctpAssocOutStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocOutStreams.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocOutStreams.setDescription("Outbound Streams according to the negotiation at association start up. This parameter has to be read-only by the manager.")
_CSctpAssocMaxRetr_Type = Unsigned32
_CSctpAssocMaxRetr_Object = MibTableColumn
cSctpAssocMaxRetr = _CSctpAssocMaxRetr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 12),
    _CSctpAssocMaxRetr_Type()
)
cSctpAssocMaxRetr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocMaxRetr.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocMaxRetr.setDescription("The maximum number of data retransmissions in the association context. This value is specific for each association and the upper layer can change it calling the appropriate primitives. This value has to be smaller than the addition of all the maximum number for all the paths (cSctpAssocRemAddressMaxPathRetrans). Recommended value: 10 attempts.")
_CSctpAssocT1expireds_Type = Counter64
_CSctpAssocT1expireds_Object = MibTableColumn
cSctpAssocT1expireds = _CSctpAssocT1expireds_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 13),
    _CSctpAssocT1expireds_Type()
)
cSctpAssocT1expireds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocT1expireds.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocT1expireds.setDescription("Number of times that T1 timer expired (timer for sending either INIT or COOKIE-ECHO chunks and receiving an acknowledgment).")
_CSctpAssocT2expireds_Type = Counter64
_CSctpAssocT2expireds_Object = MibTableColumn
cSctpAssocT2expireds = _CSctpAssocT2expireds_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 14),
    _CSctpAssocT2expireds_Type()
)
cSctpAssocT2expireds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocT2expireds.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocT2expireds.setDescription("Number of times that T2-shutdown timer expired (shutdown timer).")
_CSctpAssocRtxChunks_Type = Counter64
_CSctpAssocRtxChunks_Object = MibTableColumn
cSctpAssocRtxChunks = _CSctpAssocRtxChunks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 15),
    _CSctpAssocRtxChunks_Type()
)
cSctpAssocRtxChunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRtxChunks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRtxChunks.setDescription("Number of data chunks retransmitted to the peer in the current association.")
_CSctpAssocStartTime_Type = TimeStamp
_CSctpAssocStartTime_Object = MibTableColumn
cSctpAssocStartTime = _CSctpAssocStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 2, 1, 17),
    _CSctpAssocStartTime_Type()
)
cSctpAssocStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpAssocLocalAddressTable_Object = MibTable
cSctpAssocLocalAddressTable = _CSctpAssocLocalAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressTable.setDescription("Expanded table of cSctpAssocTable based on the AssocId index. It shows several interesting data for each local address which takes part in this association.")
_CSctpAssocLocalAddressEntry_Object = MibTableRow
cSctpAssocLocalAddressEntry = _CSctpAssocLocalAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 3, 1)
)
cSctpAssocLocalAddressEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocLocalAddressIPType"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocLocalAddressIP"),
)
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressEntry.setDescription("Local information about the available addresses.")
_CSctpAssocLocalAddressIPType_Type = InetAddressType
_CSctpAssocLocalAddressIPType_Object = MibTableColumn
cSctpAssocLocalAddressIPType = _CSctpAssocLocalAddressIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 3, 1, 1),
    _CSctpAssocLocalAddressIPType_Type()
)
cSctpAssocLocalAddressIPType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressIPType.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressIPType.setDescription("Internet type of local IP address used for this association. - unknown (0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address different from IPv4 or IPv6. This value is used in this MIB for error conditions. - ipv4 (1): An IPv4 address as defined by the InetAddressIPv4 textual convention [RFC2851]. - ipv6 (2): An IPv6 address as defined by the InetAddressIPv6 textual convention [RFC2851].")
_CSctpAssocLocalAddressIP_Type = InetAddress
_CSctpAssocLocalAddressIP_Object = MibTableColumn
cSctpAssocLocalAddressIP = _CSctpAssocLocalAddressIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 3, 1, 2),
    _CSctpAssocLocalAddressIP_Type()
)
cSctpAssocLocalAddressIP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressIP.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressIP.setDescription("The value of a local IP address available for this association. An InetAddress value is always interpreted within the context of an InetAddressType value. If SCTP are using DNS names, the mapping to IP address-es will be done at reception of INIT or INIT_ACK messages.")
_CSctpAssocLocalAddressStartTime_Type = TimeStamp
_CSctpAssocLocalAddressStartTime_Object = MibTableColumn
cSctpAssocLocalAddressStartTime = _CSctpAssocLocalAddressStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 3, 1, 3),
    _CSctpAssocLocalAddressStartTime_Type()
)
cSctpAssocLocalAddressStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocLocalAddressStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpAssocRemAddressTable_Object = MibTable
cSctpAssocRemAddressTable = _CSctpAssocRemAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cSctpAssocRemAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressTable.setDescription("Expanded table of cSctpAssocTable based on the AssocId index. It shows several interesting data for each remote peer IP address which is used in this association.")
_CSctpAssocRemAddressEntry_Object = MibTableRow
cSctpAssocRemAddressEntry = _CSctpAssocRemAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1)
)
cSctpAssocRemAddressEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressIPType"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressIP"),
)
if mibBuilder.loadTexts:
    cSctpAssocRemAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressEntry.setDescription("Information about THE most important variables for every remote IP address ")
_CSctpAssocRemAddressIPType_Type = InetAddressType
_CSctpAssocRemAddressIPType_Object = MibTableColumn
cSctpAssocRemAddressIPType = _CSctpAssocRemAddressIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 1),
    _CSctpAssocRemAddressIPType_Type()
)
cSctpAssocRemAddressIPType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressIPType.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressIPType.setDescription("Internet type of a remote IP address available for this association. - unknown (0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address different from IPv4 or IPv6. This value is used in this MIB for error conditions. - ipv4 (1): An IPv4 address as defined by the InetAddressIPv4 textual convention [RFC2851]. - ipv6 (2): An IPv6 address as defined by the InetAddressIPv6 textual convention [RFC2851].")
_CSctpAssocRemAddressIP_Type = InetAddress
_CSctpAssocRemAddressIP_Object = MibTableColumn
cSctpAssocRemAddressIP = _CSctpAssocRemAddressIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 2),
    _CSctpAssocRemAddressIP_Type()
)
cSctpAssocRemAddressIP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressIP.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressIP.setDescription("The value of a remote IP address available for this association. An InetAddress value is always interpreted within the context of an InetAddressType value.")


class _CSctpAssocRemAddressStatus_Type(Integer32):
    """Custom type cSctpAssocRemAddressStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("active", 0),
          ("inactive", 1))
    )


_CSctpAssocRemAddressStatus_Type.__name__ = "Integer32"
_CSctpAssocRemAddressStatus_Object = MibTableColumn
cSctpAssocRemAddressStatus = _CSctpAssocRemAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 3),
    _CSctpAssocRemAddressStatus_Type()
)
cSctpAssocRemAddressStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressStatus.setDescription("The current status of the remote transport address, according to [SCTP]. Active means that the threshold of no answer received from this IP address has not been reached. Inactive means that either no heartbeat was received from this address, or any other message, reaching the threshold defined by the protocol.")


class _CSctpAssocRemAddressHBFlag_Type(Integer32):
    """Custom type cSctpAssocRemAddressHBFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("active", 0),
          ("inactive", 1))
    )


_CSctpAssocRemAddressHBFlag_Type.__name__ = "Integer32"
_CSctpAssocRemAddressHBFlag_Object = MibTableColumn
cSctpAssocRemAddressHBFlag = _CSctpAssocRemAddressHBFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 4),
    _CSctpAssocRemAddressHBFlag_Type()
)
cSctpAssocRemAddressHBFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressHBFlag.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressHBFlag.setDescription("The optional Heartbeat associated to one destination transport address could be active or not (value equal to 0 or 1, respectively). An active destination transport address is the one considered available by a peer endpoint for receiving SCTP packets, as it is described in [cSctp].")
_CSctpAssocRemAddressRTO_Type = Unsigned32
_CSctpAssocRemAddressRTO_Object = MibTableColumn
cSctpAssocRemAddressRTO = _CSctpAssocRemAddressRTO_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 5),
    _CSctpAssocRemAddressRTO_Type()
)
cSctpAssocRemAddressRTO.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressRTO.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressRTO.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressRTO.setDescription("The current Retransmission Timeout. T3-rtx timer as defined in the protocol SCTP.")
_CSctpAssocRemAddressMaxPathRtx_Type = Unsigned32
_CSctpAssocRemAddressMaxPathRtx_Object = MibTableColumn
cSctpAssocRemAddressMaxPathRtx = _CSctpAssocRemAddressMaxPathRtx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 6),
    _CSctpAssocRemAddressMaxPathRtx_Type()
)
cSctpAssocRemAddressMaxPathRtx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressMaxPathRtx.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressMaxPathRtx.setDescription("Maximum number of DATA retransmissions allowed to a remote IP address before it is considered inactive, as defined in [cSctp]. Recommended value 5 attempts.")
_CSctpAssocRemAddressRtx_Type = Counter64
_CSctpAssocRemAddressRtx_Object = MibTableColumn
cSctpAssocRemAddressRtx = _CSctpAssocRemAddressRtx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 7),
    _CSctpAssocRemAddressRtx_Type()
)
cSctpAssocRemAddressRtx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressRtx.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressRtx.setDescription("Number of DATA retransmissions as defined in [cSctp].")
_CSctpAssocRemAddressStartTime_Type = TimeStamp
_CSctpAssocRemAddressStartTime_Object = MibTableColumn
cSctpAssocRemAddressStartTime = _CSctpAssocRemAddressStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 4, 1, 8),
    _CSctpAssocRemAddressStartTime_Type()
)
cSctpAssocRemAddressStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpLookupLocalPortTable_Object = MibTable
cSctpLookupLocalPortTable = _CSctpLookupLocalPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cSctpLookupLocalPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupLocalPortTable.setDescription("With the use of this table, a list of associations which use that local port can be got")
_CSctpLookupLocalPortEntry_Object = MibTableRow
cSctpLookupLocalPortEntry = _CSctpLookupLocalPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 5, 1)
)
cSctpLookupLocalPortEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocLocalSCTPPort"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
)
if mibBuilder.loadTexts:
    cSctpLookupLocalPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupLocalPortEntry.setDescription("This table is indexed by local port and association ID. Specifying a local port, we would get a list of the associations whose local port is the one specified")
_CSctpLookupLocalPortStartTime_Type = TimeStamp
_CSctpLookupLocalPortStartTime_Object = MibTableColumn
cSctpLookupLocalPortStartTime = _CSctpLookupLocalPortStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 5, 1, 1),
    _CSctpLookupLocalPortStartTime_Type()
)
cSctpLookupLocalPortStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpLookupLocalPortStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupLocalPortStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpLookupRemPortTable_Object = MibTable
cSctpLookupRemPortTable = _CSctpLookupRemPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cSctpLookupRemPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemPortTable.setDescription("With the use of this table, a list of associations which use that remote port can be got")
_CSctpLookupRemPortEntry_Object = MibTableRow
cSctpLookupRemPortEntry = _CSctpLookupRemPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 6, 1)
)
cSctpLookupRemPortEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemSCTPPort"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
)
if mibBuilder.loadTexts:
    cSctpLookupRemPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemPortEntry.setDescription("This table is indexed by remote port and association ID. Specifying a remote port we would get a list of the associations whose local port is the one specified ")
_CSctpLookupRemPortStartTime_Type = TimeStamp
_CSctpLookupRemPortStartTime_Object = MibTableColumn
cSctpLookupRemPortStartTime = _CSctpLookupRemPortStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 6, 1, 1),
    _CSctpLookupRemPortStartTime_Type()
)
cSctpLookupRemPortStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpLookupRemPortStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemPortStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpLookupRemHostNameTable_Object = MibTable
cSctpLookupRemHostNameTable = _CSctpLookupRemHostNameTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cSctpLookupRemHostNameTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemHostNameTable.setDescription("With the use of this table, a list of associations with that particular host can be got")
_CSctpLookupRemHostNameEntry_Object = MibTableRow
cSctpLookupRemHostNameEntry = _CSctpLookupRemHostNameEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 7, 1)
)
cSctpLookupRemHostNameEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemHostName"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
)
if mibBuilder.loadTexts:
    cSctpLookupRemHostNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemHostNameEntry.setDescription("This table is indexed by remote host name and association ID. Specifying a host name we would get a list of the associations specifying that host name as the remote one")
_CSctpLookupRemHostNameStartTime_Type = TimeStamp
_CSctpLookupRemHostNameStartTime_Object = MibTableColumn
cSctpLookupRemHostNameStartTime = _CSctpLookupRemHostNameStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 7, 1, 1),
    _CSctpLookupRemHostNameStartTime_Type()
)
cSctpLookupRemHostNameStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpLookupRemHostNameStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemHostNameStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpLookupRemPrimIPAddrTable_Object = MibTable
cSctpLookupRemPrimIPAddrTable = _CSctpLookupRemPrimIPAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cSctpLookupRemPrimIPAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemPrimIPAddrTable.setDescription("With the use of this table, it can be got a list of associations that have that the specified IP address as primary within the remote set of active addresses ")
_CSctpLookupRemPrimIPAddrEntry_Object = MibTableRow
cSctpLookupRemPrimIPAddrEntry = _CSctpLookupRemPrimIPAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 8, 1)
)
cSctpLookupRemPrimIPAddrEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemPrimaryAddressType"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemPrimaryAddress"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
)
if mibBuilder.loadTexts:
    cSctpLookupRemPrimIPAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemPrimIPAddrEntry.setDescription("This table is indexed by primary address and association ID. Specifying a primary address, we would get a list of the associations that have the specified remote IP address marked as primary. ")
_CSctpLookupRemPrimIPAddrStartTime_Type = TimeStamp
_CSctpLookupRemPrimIPAddrStartTime_Object = MibTableColumn
cSctpLookupRemPrimIPAddrStartTime = _CSctpLookupRemPrimIPAddrStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 8, 1, 1),
    _CSctpLookupRemPrimIPAddrStartTime_Type()
)
cSctpLookupRemPrimIPAddrStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpLookupRemPrimIPAddrStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemPrimIPAddrStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpLookupRemIPAddrTable_Object = MibTable
cSctpLookupRemIPAddrTable = _CSctpLookupRemIPAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 9)
)
if mibBuilder.loadTexts:
    cSctpLookupRemIPAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemIPAddrTable.setDescription("With the use of this table, a list of associations that have the specified IP address as one of the remote ones can be got.")
_CSctpLookupRemIPAddrEntry_Object = MibTableRow
cSctpLookupRemIPAddrEntry = _CSctpLookupRemIPAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 9, 1)
)
cSctpLookupRemIPAddrEntry.setIndexNames(
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressIPType"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressIP"),
    (0, "CISCO-IETF-SCTP-MIB", "cSctpAssocId"),
)
if mibBuilder.loadTexts:
    cSctpLookupRemIPAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemIPAddrEntry.setDescription("This table is indexed by a remote IP address and association ID. Specifying an IP address we would get a list of the associations that have the specified IP address included within the set of remote IP addresses")
_CSctpLookupRemIPAddrStartTime_Type = TimeStamp
_CSctpLookupRemIPAddrStartTime_Object = MibTableColumn
cSctpLookupRemIPAddrStartTime = _CSctpLookupRemIPAddrStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 1, 2, 9, 1, 1),
    _CSctpLookupRemIPAddrStartTime_Type()
)
cSctpLookupRemIPAddrStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpLookupRemIPAddrStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cSctpLookupRemIPAddrStartTime.setDescription("The value of SysUpTime at the time that this row was created.")
_CSctpConformance_ObjectIdentity = ObjectIdentity
cSctpConformance = _CSctpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2)
)
_CSctpGroups_ObjectIdentity = ObjectIdentity
cSctpGroups = _CSctpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1)
)
_CSctpCompliances_ObjectIdentity = ObjectIdentity
cSctpCompliances = _CSctpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 2)
)

# Managed Objects groups

cSctpGeneralVariablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1, 1)
)
cSctpGeneralVariablesGroup.setObjects(
      *(("CISCO-IETF-SCTP-MIB", "cSctpRtoAlgorithm"),
        ("CISCO-IETF-SCTP-MIB", "cSctpRtoMin"),
        ("CISCO-IETF-SCTP-MIB", "cSctpRtoMax"),
        ("CISCO-IETF-SCTP-MIB", "cSctpRtoInitial"),
        ("CISCO-IETF-SCTP-MIB", "cSctpMaxAssoc"),
        ("CISCO-IETF-SCTP-MIB", "cSctpValCookieLife"),
        ("CISCO-IETF-SCTP-MIB", "cSctpMaxInitRetr"))
)
if mibBuilder.loadTexts:
    cSctpGeneralVariablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpGeneralVariablesGroup.setDescription("Common parameters for all the associations. They can usually be referred as configuration parameters")

cSctpStateStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1, 2)
)
cSctpStateStatGroup.setObjects(
      *(("CISCO-IETF-SCTP-MIB", "cSctpCurrEstab"),
        ("CISCO-IETF-SCTP-MIB", "cSctpActiveEstabs"),
        ("CISCO-IETF-SCTP-MIB", "cSctpPassiveEstabs"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAborteds"),
        ("CISCO-IETF-SCTP-MIB", "cSctpShutdowns"))
)
if mibBuilder.loadTexts:
    cSctpStateStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStateStatGroup.setDescription("The cSctp group of objects to control state changes in the SCTP protocol local layer. They include the data for all the associations.")

cSctpOtherStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1, 3)
)
cSctpOtherStatGroup.setObjects(
      *(("CISCO-IETF-SCTP-MIB", "cSctpStatOutOfBlues"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatChecksumErrors"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatSentCtrlChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatSentOrderChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatSentUnorderChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatRecCtrlChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatRecOrderChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatRecUnorderChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatFragmentedUsrMessages"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatReassembledUsrMessages"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatSentSCTPPacks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStatRecSCTPPacks"))
)
if mibBuilder.loadTexts:
    cSctpOtherStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpOtherStatGroup.setDescription("The cSctp group of objects providing for management of SCTP most common statistics for the local SCTP layer.")

cSctpAssocTablesVariablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1, 4)
)
cSctpAssocTablesVariablesGroup.setObjects(
      *(("CISCO-IETF-SCTP-MIB", "cSctpAssocRemHostName"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocLocalSCTPPort"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemSCTPPort"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemPrimaryAddressType"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemPrimaryAddress"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocHeartBeatTimer"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocState"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocInStreams"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocOutStreams"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocMaxRetr"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocT1expireds"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocT2expireds"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRtxChunks"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocStartTime"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocLocalAddressStartTime"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressStatus"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressHBFlag"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressRTO"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressMaxPathRtx"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressStartTime"))
)
if mibBuilder.loadTexts:
    cSctpAssocTablesVariablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocTablesVariablesGroup.setDescription("The sctp group of objects to manage specific local and remote SCTP variables (local and remote tables). These variables include all the SCTP basic features.")

cSctpAssocStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1, 5)
)
cSctpAssocStatGroup.setObjects(
    ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressRtx")
)
if mibBuilder.loadTexts:
    cSctpAssocStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocStatGroup.setDescription("The cSctp group of objects to manage SCTP statistics related to the remote endpoint.")

cSctpInverseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 1, 6)
)
cSctpInverseGroup.setObjects(
      *(("CISCO-IETF-SCTP-MIB", "cSctpLookupLocalPortStartTime"),
        ("CISCO-IETF-SCTP-MIB", "cSctpLookupRemPortStartTime"),
        ("CISCO-IETF-SCTP-MIB", "cSctpLookupRemHostNameStartTime"),
        ("CISCO-IETF-SCTP-MIB", "cSctpLookupRemPrimIPAddrStartTime"),
        ("CISCO-IETF-SCTP-MIB", "cSctpLookupRemIPAddrStartTime"))
)
if mibBuilder.loadTexts:
    cSctpInverseGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpInverseGroup.setDescription("Objects used in the inverse lookup table.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cSctpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 75, 2, 2, 1)
)
cSctpCompliance.setObjects(
      *(("CISCO-IETF-SCTP-MIB", "cSctpGeneralVariablesGroup"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocTablesVariablesGroup"),
        ("CISCO-IETF-SCTP-MIB", "cSctpStateStatGroup"),
        ("CISCO-IETF-SCTP-MIB", "cSctpOtherStatGroup"),
        ("CISCO-IETF-SCTP-MIB", "cSctpAssocStatGroup"),
        ("CISCO-IETF-SCTP-MIB", "cSctpInverseGroup"))
)
if mibBuilder.loadTexts:
    cSctpCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSctpCompliance.setDescription("The compliance statement for SNMPv3 entities which implement SCTP. As a remark, the not-accessible objects: cSctpAssocLocalAddressIPType and cSctpAssocRemAddressIPType do not support the dns(4)type since the use of the host names is limited to first stage, when the association is being established. cSctpAssocLocalAddressIP and cSctpAssocRemAddressIP will only accept the size of 4 or 16 because it is only required to support IPv4 and unique IPv6 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-SCTP-MIB",
    **{"InetPortNumber": InetPortNumber,
       "cSctpMIB": cSctpMIB,
       "cSctpObjects": cSctpObjects,
       "cSctpScalars": cSctpScalars,
       "cSctpRtoAlgorithm": cSctpRtoAlgorithm,
       "cSctpRtoMin": cSctpRtoMin,
       "cSctpRtoMax": cSctpRtoMax,
       "cSctpRtoInitial": cSctpRtoInitial,
       "cSctpMaxAssoc": cSctpMaxAssoc,
       "cSctpValCookieLife": cSctpValCookieLife,
       "cSctpMaxInitRetr": cSctpMaxInitRetr,
       "cSctpCurrEstab": cSctpCurrEstab,
       "cSctpActiveEstabs": cSctpActiveEstabs,
       "cSctpPassiveEstabs": cSctpPassiveEstabs,
       "cSctpAborteds": cSctpAborteds,
       "cSctpShutdowns": cSctpShutdowns,
       "cSctpStatOutOfBlues": cSctpStatOutOfBlues,
       "cSctpStatChecksumErrors": cSctpStatChecksumErrors,
       "cSctpStatSentCtrlChunks": cSctpStatSentCtrlChunks,
       "cSctpStatSentOrderChunks": cSctpStatSentOrderChunks,
       "cSctpStatSentUnorderChunks": cSctpStatSentUnorderChunks,
       "cSctpStatRecCtrlChunks": cSctpStatRecCtrlChunks,
       "cSctpStatRecOrderChunks": cSctpStatRecOrderChunks,
       "cSctpStatRecUnorderChunks": cSctpStatRecUnorderChunks,
       "cSctpStatFragmentedUsrMessages": cSctpStatFragmentedUsrMessages,
       "cSctpStatReassembledUsrMessages": cSctpStatReassembledUsrMessages,
       "cSctpStatSentSCTPPacks": cSctpStatSentSCTPPacks,
       "cSctpStatRecSCTPPacks": cSctpStatRecSCTPPacks,
       "cSctpTables": cSctpTables,
       "cSctpAssocTable": cSctpAssocTable,
       "cSctpAssocEntry": cSctpAssocEntry,
       "cSctpAssocId": cSctpAssocId,
       "cSctpAssocRemHostName": cSctpAssocRemHostName,
       "cSctpAssocLocalSCTPPort": cSctpAssocLocalSCTPPort,
       "cSctpAssocRemSCTPPort": cSctpAssocRemSCTPPort,
       "cSctpAssocRemPrimaryAddressType": cSctpAssocRemPrimaryAddressType,
       "cSctpAssocRemPrimaryAddress": cSctpAssocRemPrimaryAddress,
       "cSctpAssocHeartBeatTimer": cSctpAssocHeartBeatTimer,
       "cSctpAssocState": cSctpAssocState,
       "cSctpAssocInStreams": cSctpAssocInStreams,
       "cSctpAssocOutStreams": cSctpAssocOutStreams,
       "cSctpAssocMaxRetr": cSctpAssocMaxRetr,
       "cSctpAssocT1expireds": cSctpAssocT1expireds,
       "cSctpAssocT2expireds": cSctpAssocT2expireds,
       "cSctpAssocRtxChunks": cSctpAssocRtxChunks,
       "cSctpAssocStartTime": cSctpAssocStartTime,
       "cSctpAssocLocalAddressTable": cSctpAssocLocalAddressTable,
       "cSctpAssocLocalAddressEntry": cSctpAssocLocalAddressEntry,
       "cSctpAssocLocalAddressIPType": cSctpAssocLocalAddressIPType,
       "cSctpAssocLocalAddressIP": cSctpAssocLocalAddressIP,
       "cSctpAssocLocalAddressStartTime": cSctpAssocLocalAddressStartTime,
       "cSctpAssocRemAddressTable": cSctpAssocRemAddressTable,
       "cSctpAssocRemAddressEntry": cSctpAssocRemAddressEntry,
       "cSctpAssocRemAddressIPType": cSctpAssocRemAddressIPType,
       "cSctpAssocRemAddressIP": cSctpAssocRemAddressIP,
       "cSctpAssocRemAddressStatus": cSctpAssocRemAddressStatus,
       "cSctpAssocRemAddressHBFlag": cSctpAssocRemAddressHBFlag,
       "cSctpAssocRemAddressRTO": cSctpAssocRemAddressRTO,
       "cSctpAssocRemAddressMaxPathRtx": cSctpAssocRemAddressMaxPathRtx,
       "cSctpAssocRemAddressRtx": cSctpAssocRemAddressRtx,
       "cSctpAssocRemAddressStartTime": cSctpAssocRemAddressStartTime,
       "cSctpLookupLocalPortTable": cSctpLookupLocalPortTable,
       "cSctpLookupLocalPortEntry": cSctpLookupLocalPortEntry,
       "cSctpLookupLocalPortStartTime": cSctpLookupLocalPortStartTime,
       "cSctpLookupRemPortTable": cSctpLookupRemPortTable,
       "cSctpLookupRemPortEntry": cSctpLookupRemPortEntry,
       "cSctpLookupRemPortStartTime": cSctpLookupRemPortStartTime,
       "cSctpLookupRemHostNameTable": cSctpLookupRemHostNameTable,
       "cSctpLookupRemHostNameEntry": cSctpLookupRemHostNameEntry,
       "cSctpLookupRemHostNameStartTime": cSctpLookupRemHostNameStartTime,
       "cSctpLookupRemPrimIPAddrTable": cSctpLookupRemPrimIPAddrTable,
       "cSctpLookupRemPrimIPAddrEntry": cSctpLookupRemPrimIPAddrEntry,
       "cSctpLookupRemPrimIPAddrStartTime": cSctpLookupRemPrimIPAddrStartTime,
       "cSctpLookupRemIPAddrTable": cSctpLookupRemIPAddrTable,
       "cSctpLookupRemIPAddrEntry": cSctpLookupRemIPAddrEntry,
       "cSctpLookupRemIPAddrStartTime": cSctpLookupRemIPAddrStartTime,
       "cSctpConformance": cSctpConformance,
       "cSctpGroups": cSctpGroups,
       "cSctpGeneralVariablesGroup": cSctpGeneralVariablesGroup,
       "cSctpStateStatGroup": cSctpStateStatGroup,
       "cSctpOtherStatGroup": cSctpOtherStatGroup,
       "cSctpAssocTablesVariablesGroup": cSctpAssocTablesVariablesGroup,
       "cSctpAssocStatGroup": cSctpAssocStatGroup,
       "cSctpInverseGroup": cSctpInverseGroup,
       "cSctpCompliances": cSctpCompliances,
       "cSctpCompliance": cSctpCompliance}
)
