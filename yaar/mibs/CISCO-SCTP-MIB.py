# SNMP MIB module (CISCO-SCTP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SCTP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:09 2026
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

ceSctpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74)
)
if mibBuilder.loadTexts:
    ceSctpMIB.setRevisions(
        ("2005-12-21 00:00",
         "2001-06-07 00:00")
    )
if mibBuilder.loadTexts:
    ceSctpMIB.setLastUpdated("200512210000Z")
if mibBuilder.loadTexts:
    ceSctpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ceSctpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: tac@cisco.com")
if mibBuilder.loadTexts:
    ceSctpMIB.setDescription("The MIB module for managing SCTP implementation.")


# Types definitions


# TEXTUAL-CONVENTIONS



class InetAddressType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              16)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("ipv4", 1),
          ("ipv6", 2),
          ("dns", 16))
    )

    if mibBuilder.loadTexts:
        description = "A value that represents a type of Internet address. unknown(0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address which is not in one of the formats defined below. ipv4(1) An IPv4 address as defined by the InetAddressIPv4 textual convention. ipv6(2) An IPv6 address as defined by the InetAddressIPv6 textual convention. dns(16) A DNS domain name as defined by the InetAddressDNS textual convention. Each definition of a concrete InetAddressType value must be accompanied by a definition of a textual convention for use with that InetAddressType. The InetAddressType textual convention SHOULD NOT be subtyped in object type definitions to support future extensions. It MAY be subtyped in compliance statements in order to require only a subset of these address types for a compliant implementation."


class InetAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Denotes a generic Internet address. An InetAddress value is always interpreted within the context of an InetAddressType value. The InetAddressType object which defines the context must be registered immediately before the object which uses the InetAddress textual convention. In other words, the object identifiers for the InetAddressType object and the InetAddress object MUST have the same length and the last sub-identifier of the InetAddressType object MUST be 1 less than the last sub-identifier of the InetAddress object. When this textual convention is used as the syntax of an index object, there may be issues with the limit of 128 sub-identifiers specified in SMIv2, STD 58. In this case, the OBJECT-TYPE declaration MUST include a 'SIZE' clause to limit the number of potential instance sub-identifiers."


# MIB Managed Objects in the order of their OIDs

_CeSctpObjects_ObjectIdentity = ObjectIdentity
ceSctpObjects = _CeSctpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1)
)
_CeSctpScalars_ObjectIdentity = ObjectIdentity
ceSctpScalars = _CeSctpScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1)
)


class _CeSctpRtoAlgorithm_Type(Integer32):
    """Custom type ceSctpRtoAlgorithm based on Integer32"""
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


_CeSctpRtoAlgorithm_Type.__name__ = "Integer32"
_CeSctpRtoAlgorithm_Object = MibScalar
ceSctpRtoAlgorithm = _CeSctpRtoAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 1),
    _CeSctpRtoAlgorithm_Type()
)
ceSctpRtoAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpRtoAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpRtoAlgorithm.setDescription("The algorithm used to determine the timeout value (T3-rtx) used for re-transmitting unacknowledged chunks.")


class _CeSctpMaxAssociations_Type(Unsigned32):
    """Custom type ceSctpMaxAssociations based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_CeSctpMaxAssociations_Type.__name__ = "Unsigned32"
_CeSctpMaxAssociations_Object = MibScalar
ceSctpMaxAssociations = _CeSctpMaxAssociations_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 2),
    _CeSctpMaxAssociations_Type()
)
ceSctpMaxAssociations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpMaxAssociations.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpMaxAssociations.setDescription("The maximum number of associations that can be supported by this implementation. set to zero to indicate unlimited.")
_CeSctpCurrEstab_Type = Counter32
_CeSctpCurrEstab_Object = MibScalar
ceSctpCurrEstab = _CeSctpCurrEstab_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 3),
    _CeSctpCurrEstab_Type()
)
ceSctpCurrEstab.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpCurrEstab.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpCurrEstab.setDescription("The number of SCTP associations for which the current state is either ESTABLISHED, SHUTDOWN-RECEIVED or SHUTDOWN-PENDING.")
_CeSctpActiveEstab_Type = Counter32
_CeSctpActiveEstab_Object = MibScalar
ceSctpActiveEstab = _CeSctpActiveEstab_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 4),
    _CeSctpActiveEstab_Type()
)
ceSctpActiveEstab.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpActiveEstab.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpActiveEstab.setDescription("The number of times that SCTP associations have made a direct transition to the ESTABLISH state from the COOKIE-ECHOED state: COOKIE-ECHOED -> ESTABLISHED. The upper layer has initiated the association attempt.")
_CeSctpPassiveEstab_Type = Counter32
_CeSctpPassiveEstab_Object = MibScalar
ceSctpPassiveEstab = _CeSctpPassiveEstab_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 5),
    _CeSctpPassiveEstab_Type()
)
ceSctpPassiveEstab.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpPassiveEstab.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpPassiveEstab.setDescription("The number of times that SCTP associations have made a direct transition to the ESTABLISHED state from the CLOSED state: CLOSED -> ESTABLISHED. The remote endpoint has initiated the association attempt.")
_CeSctpAborted_Type = Counter32
_CeSctpAborted_Object = MibScalar
ceSctpAborted = _CeSctpAborted_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 6),
    _CeSctpAborted_Type()
)
ceSctpAborted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAborted.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAborted.setDescription("The number of times that SCTP associations have made a direct transition to the CLOSED state from any state using the primitive 'ABORT': AnyState --Abort--> CLOSED. Ungraceful termination of the association.")
_CeSctpShutdowns_Type = Counter32
_CeSctpShutdowns_Object = MibScalar
ceSctpShutdowns = _CeSctpShutdowns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 7),
    _CeSctpShutdowns_Type()
)
ceSctpShutdowns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpShutdowns.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpShutdowns.setDescription("The number of times that SCTP associations have made a direct transition to the CLOSE state from either the SHUTDOWN-SENT state or the SHUTDOWN-ACK-SENT state. Graceful termination of the association.")
_CeSctpStatBytesRec_Type = Counter64
_CeSctpStatBytesRec_Object = MibScalar
ceSctpStatBytesRec = _CeSctpStatBytesRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 8),
    _CeSctpStatBytesRec_Type()
)
ceSctpStatBytesRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatBytesRec.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatBytesRec.setDescription("Number of bytes received(does not include retransmissions).")
_CeSctpStatBytesSent_Type = Counter64
_CeSctpStatBytesSent_Object = MibScalar
ceSctpStatBytesSent = _CeSctpStatBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 9),
    _CeSctpStatBytesSent_Type()
)
ceSctpStatBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatBytesSent.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatBytesSent.setDescription("Number of bytes sent(does not include retransmissions).")
_CeSctpStatChunksDiscard_Type = Counter64
_CeSctpStatChunksDiscard_Object = MibScalar
ceSctpStatChunksDiscard = _CeSctpStatChunksDiscard_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 10),
    _CeSctpStatChunksDiscard_Type()
)
ceSctpStatChunksDiscard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksDiscard.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksDiscard.setDescription("Number of chunks that were discarded.")
_CeSctpStatChunksSent_Type = Counter64
_CeSctpStatChunksSent_Object = MibScalar
ceSctpStatChunksSent = _CeSctpStatChunksSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 11),
    _CeSctpStatChunksSent_Type()
)
ceSctpStatChunksSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksSent.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksSent.setDescription("Number of SCTP control and data chunks, sent to the peers (no retransmissions included).")
_CeSctpStatChunksSentControl_Type = Counter64
_CeSctpStatChunksSentControl_Object = MibScalar
ceSctpStatChunksSentControl = _CeSctpStatChunksSentControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 12),
    _CeSctpStatChunksSentControl_Type()
)
ceSctpStatChunksSentControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksSentControl.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksSentControl.setDescription("Number of SCTP control chunks sent to the peers (no retransmissions included).")
_CeSctpStatChunksSentOrdered_Type = Counter64
_CeSctpStatChunksSentOrdered_Object = MibScalar
ceSctpStatChunksSentOrdered = _CeSctpStatChunksSentOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 13),
    _CeSctpStatChunksSentOrdered_Type()
)
ceSctpStatChunksSentOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksSentOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksSentOrdered.setDescription("Number of SCTP data chunks sent that required order to be maintained. (no retransmissions included).")
_CeSctpStatChunksSentUnOrdered_Type = Counter64
_CeSctpStatChunksSentUnOrdered_Object = MibScalar
ceSctpStatChunksSentUnOrdered = _CeSctpStatChunksSentUnOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 14),
    _CeSctpStatChunksSentUnOrdered_Type()
)
ceSctpStatChunksSentUnOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksSentUnOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksSentUnOrdered.setDescription("Number of SCTP data chunks sent that do not required order to be maintained. (no retransmissions included).")
_CeSctpStatChunksRec_Type = Counter64
_CeSctpStatChunksRec_Object = MibScalar
ceSctpStatChunksRec = _CeSctpStatChunksRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 15),
    _CeSctpStatChunksRec_Type()
)
ceSctpStatChunksRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksRec.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksRec.setDescription("Number of SCTP control and data chunks, received from the peers (no retransmissions included).")
_CeSctpStatChunksRecControl_Type = Counter64
_CeSctpStatChunksRecControl_Object = MibScalar
ceSctpStatChunksRecControl = _CeSctpStatChunksRecControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 16),
    _CeSctpStatChunksRecControl_Type()
)
ceSctpStatChunksRecControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksRecControl.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksRecControl.setDescription("Number of SCTP control chucks received from peers (no retransmissions included).")
_CeSctpStatChunksRecOrdered_Type = Counter64
_CeSctpStatChunksRecOrdered_Object = MibScalar
ceSctpStatChunksRecOrdered = _CeSctpStatChunksRecOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 17),
    _CeSctpStatChunksRecOrdered_Type()
)
ceSctpStatChunksRecOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksRecOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksRecOrdered.setDescription("Number of SCTP data chunks received that required order to be maintained. (no retransmissions included).")
_CeSctpStatChunksRecUnOrdered_Type = Counter64
_CeSctpStatChunksRecUnOrdered_Object = MibScalar
ceSctpStatChunksRecUnOrdered = _CeSctpStatChunksRecUnOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 18),
    _CeSctpStatChunksRecUnOrdered_Type()
)
ceSctpStatChunksRecUnOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksRecUnOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksRecUnOrdered.setDescription("Number of SCTP data chunks received that do not required order to be maintained. (no retransmissions included).")
_CeSctpStatDatagramsRec_Type = Counter64
_CeSctpStatDatagramsRec_Object = MibScalar
ceSctpStatDatagramsRec = _CeSctpStatDatagramsRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 19),
    _CeSctpStatDatagramsRec_Type()
)
ceSctpStatDatagramsRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatDatagramsRec.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatDatagramsRec.setDescription("Number datagrams sent(does not include retransmissions).")
_CeSctpStatDatagramsSent_Type = Counter64
_CeSctpStatDatagramsSent_Object = MibScalar
ceSctpStatDatagramsSent = _CeSctpStatDatagramsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 20),
    _CeSctpStatDatagramsSent_Type()
)
ceSctpStatDatagramsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatDatagramsSent.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatDatagramsSent.setDescription("Number datagrams sent(does not include retransmissions).")
_CeSctpStatFragmentedUsrMessages_Type = Counter64
_CeSctpStatFragmentedUsrMessages_Object = MibScalar
ceSctpStatFragmentedUsrMessages = _CeSctpStatFragmentedUsrMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 21),
    _CeSctpStatFragmentedUsrMessages_Type()
)
ceSctpStatFragmentedUsrMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatFragmentedUsrMessages.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatFragmentedUsrMessages.setDescription("Number of user messages that have to be fragmented because of the MTU.")
_CeSctpStatReassembledUsrMessages_Type = Counter64
_CeSctpStatReassembledUsrMessages_Object = MibScalar
ceSctpStatReassembledUsrMessages = _CeSctpStatReassembledUsrMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 22),
    _CeSctpStatReassembledUsrMessages_Type()
)
ceSctpStatReassembledUsrMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatReassembledUsrMessages.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatReassembledUsrMessages.setDescription("Number of user messages reassembled.")
_CeSctpStatChunksReTrans_Type = Counter64
_CeSctpStatChunksReTrans_Object = MibScalar
ceSctpStatChunksReTrans = _CeSctpStatChunksReTrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 23),
    _CeSctpStatChunksReTrans_Type()
)
ceSctpStatChunksReTrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatChunksReTrans.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatChunksReTrans.setDescription("Number of chunks that were re-transmitted.")
_CeSctpStatOutOfBlue_Type = Counter64
_CeSctpStatOutOfBlue_Object = MibScalar
ceSctpStatOutOfBlue = _CeSctpStatOutOfBlue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 24),
    _CeSctpStatOutOfBlue_Type()
)
ceSctpStatOutOfBlue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatOutOfBlue.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatOutOfBlue.setDescription("Number of out of the blue packets (SCTP packet correctly formed -right checksum- but the receiver is not able to identify the association to which this packet belongs) received by the host.")
_CeSctpStatT1expired_Type = Counter32
_CeSctpStatT1expired_Object = MibScalar
ceSctpStatT1expired = _CeSctpStatT1expired_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 25),
    _CeSctpStatT1expired_Type()
)
ceSctpStatT1expired.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatT1expired.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatT1expired.setDescription("Number of times that T1 timer expired (timer for sending either INIT or COOKIE-ECHO chunks and receiving an acknowledgment).")
_CeSctpStatT2expired_Type = Counter32
_CeSctpStatT2expired_Object = MibScalar
ceSctpStatT2expired = _CeSctpStatT2expired_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 1, 26),
    _CeSctpStatT2expired_Type()
)
ceSctpStatT2expired.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpStatT2expired.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStatT2expired.setDescription("Number of times that T2-shutdown timer expired (shutdown timer).")
_CeSctpTables_ObjectIdentity = ObjectIdentity
ceSctpTables = _CeSctpTables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2)
)
_CeSctpAssocTable_Object = MibTable
ceSctpAssocTable = _CeSctpAssocTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ceSctpAssocTable.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocTable.setDescription("A table containing SCTP association-specific information.")
_CeSctpAssocEntry_Object = MibTableRow
ceSctpAssocEntry = _CeSctpAssocEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1)
)
ceSctpAssocEntry.setIndexNames(
    (0, "CISCO-SCTP-MIB", "ceSctpAssocId"),
)
if mibBuilder.loadTexts:
    ceSctpAssocEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocEntry.setDescription("General common variables and statistics for the whole association.")


class _CeSctpAssocId_Type(Unsigned32):
    """Custom type ceSctpAssocId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CeSctpAssocId_Type.__name__ = "Unsigned32"
_CeSctpAssocId_Object = MibTableColumn
ceSctpAssocId = _CeSctpAssocId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 1),
    _CeSctpAssocId_Type()
)
ceSctpAssocId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceSctpAssocId.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocId.setDescription("Association Identification. Value identifying the association (typically the Initiate Verification Tag).")


class _CeSctpAssocState_Type(Integer32):
    """Custom type ceSctpAssocState based on Integer32"""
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
              9,
              10)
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
          ("deleteTCB", 9),
          ("retrieval", 10))
    )


_CeSctpAssocState_Type.__name__ = "Integer32"
_CeSctpAssocState_Object = MibTableColumn
ceSctpAssocState = _CeSctpAssocState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 2),
    _CeSctpAssocState_Type()
)
ceSctpAssocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocState.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocState.setDescription("The state of this SCTP association. As in TCP, the only value which may be set by a management station is deleteTCB. Accordingly, it is appropriate for an agent to return a 'badValue' response if a management station attempts to set this object to any other value. If a management station sets this object to the value deleteTCB(9), then this has the effect of deleting the TCB (as defined in SCTP) of the corresponding association on the managed node, resulting in immediate termination of the association. As an implementation-specific option, an ABORT chunk may be sent from the managed node to the other SCTP endpoint.")
_CeSctpAssocUpTime_Type = TimeTicks
_CeSctpAssocUpTime_Object = MibTableColumn
ceSctpAssocUpTime = _CeSctpAssocUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 3),
    _CeSctpAssocUpTime_Type()
)
ceSctpAssocUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocUpTime.setDescription("Time association has been in established state.")


class _CeSctpAssocRtoMin_Type(Unsigned32):
    """Custom type ceSctpAssocRtoMin based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocRtoMin_Type.__name__ = "Unsigned32"
_CeSctpAssocRtoMin_Object = MibTableColumn
ceSctpAssocRtoMin = _CeSctpAssocRtoMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 4),
    _CeSctpAssocRtoMin_Type()
)
ceSctpAssocRtoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRtoMin.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRtoMin.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocRtoMin.setDescription("The minimum value permitted by a SCTP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. Minimum recommended value is 1000 milliseconds. Some telephone applications could require less than 1 second.")


class _CeSctpAssocRtoMax_Type(Unsigned32):
    """Custom type ceSctpAssocRtoMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocRtoMax_Type.__name__ = "Unsigned32"
_CeSctpAssocRtoMax_Object = MibTableColumn
ceSctpAssocRtoMax = _CeSctpAssocRtoMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 5),
    _CeSctpAssocRtoMax_Type()
)
ceSctpAssocRtoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRtoMax.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRtoMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocRtoMax.setDescription("The maximum value permitted by a SCTP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. Recommended value is 60000 milliseconds.")


class _CeSctpAssocRtoInitial_Type(Unsigned32):
    """Custom type ceSctpAssocRtoInitial based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocRtoInitial_Type.__name__ = "Unsigned32"
_CeSctpAssocRtoInitial_Object = MibTableColumn
ceSctpAssocRtoInitial = _CeSctpAssocRtoInitial_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 6),
    _CeSctpAssocRtoInitial_Type()
)
ceSctpAssocRtoInitial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRtoInitial.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRtoInitial.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocRtoInitial.setDescription("Initial value for the Retransmission timer. Recommended value is 3000 milliseconds.")


class _CeSctpAssocValCookieLife_Type(Unsigned32):
    """Custom type ceSctpAssocValCookieLife based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocValCookieLife_Type.__name__ = "Unsigned32"
_CeSctpAssocValCookieLife_Object = MibTableColumn
ceSctpAssocValCookieLife = _CeSctpAssocValCookieLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 7),
    _CeSctpAssocValCookieLife_Type()
)
ceSctpAssocValCookieLife.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocValCookieLife.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocValCookieLife.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocValCookieLife.setDescription("Valid cookie life in the 4-way start-up handshake procedure. Recommended value: 60000 milliseconds.")


class _CeSctpAssocMaxInitRetr_Type(Unsigned32):
    """Custom type ceSctpAssocMaxInitRetr based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocMaxInitRetr_Type.__name__ = "Unsigned32"
_CeSctpAssocMaxInitRetr_Object = MibTableColumn
ceSctpAssocMaxInitRetr = _CeSctpAssocMaxInitRetr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 8),
    _CeSctpAssocMaxInitRetr_Type()
)
ceSctpAssocMaxInitRetr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocMaxInitRetr.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocMaxInitRetr.setDescription("The maximum number of retransmissions at the start-up phase (INIT and COOKIE ECHO chunks). Recommended value: 8 attempts.")


class _CeSctpAssocInitialT1_Type(Unsigned32):
    """Custom type ceSctpAssocInitialT1 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocInitialT1_Type.__name__ = "Unsigned32"
_CeSctpAssocInitialT1_Object = MibTableColumn
ceSctpAssocInitialT1 = _CeSctpAssocInitialT1_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 9),
    _CeSctpAssocInitialT1_Type()
)
ceSctpAssocInitialT1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocInitialT1.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocInitialT1.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocInitialT1.setDescription("Initial value for the Start-up T1 timer.")


class _CeSctpAssocInitialT2_Type(Unsigned32):
    """Custom type ceSctpAssocInitialT2 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CeSctpAssocInitialT2_Type.__name__ = "Unsigned32"
_CeSctpAssocInitialT2_Object = MibTableColumn
ceSctpAssocInitialT2 = _CeSctpAssocInitialT2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 10),
    _CeSctpAssocInitialT2_Type()
)
ceSctpAssocInitialT2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocInitialT2.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocInitialT2.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocInitialT2.setDescription("Initial value for the Shutdown T2-shutdown timer.")


class _CeSctpAssocRemHostName_Type(OctetString):
    """Custom type ceSctpAssocRemHostName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CeSctpAssocRemHostName_Type.__name__ = "OctetString"
_CeSctpAssocRemHostName_Object = MibTableColumn
ceSctpAssocRemHostName = _CeSctpAssocRemHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 11),
    _CeSctpAssocRemHostName_Type()
)
ceSctpAssocRemHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemHostName.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemHostName.setDescription("Peer's DNS name. If no DNS domain name was received at init time (embedded in the INIT or INIT-ACK chunk) from the peer, this entry will be meaningless, therefore it will contain a NULL value. Otherwise, the remote host name received at init time will be stored.")


class _CeSctpAssocLocalSCTPPort_Type(Unsigned32):
    """Custom type ceSctpAssocLocalSCTPPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4096, 32767),
    )


_CeSctpAssocLocalSCTPPort_Type.__name__ = "Unsigned32"
_CeSctpAssocLocalSCTPPort_Object = MibTableColumn
ceSctpAssocLocalSCTPPort = _CeSctpAssocLocalSCTPPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 12),
    _CeSctpAssocLocalSCTPPort_Type()
)
ceSctpAssocLocalSCTPPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocLocalSCTPPort.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocalSCTPPort.setDescription("Local SCTP port number used for this association.")


class _CeSctpAssocRemSCTPPort_Type(Unsigned32):
    """Custom type ceSctpAssocRemSCTPPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4096, 32767),
    )


_CeSctpAssocRemSCTPPort_Type.__name__ = "Unsigned32"
_CeSctpAssocRemSCTPPort_Object = MibTableColumn
ceSctpAssocRemSCTPPort = _CeSctpAssocRemSCTPPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 13),
    _CeSctpAssocRemSCTPPort_Type()
)
ceSctpAssocRemSCTPPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemSCTPPort.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemSCTPPort.setDescription("Remote SCTP port number used for this association.")
_CeSctpAssocRemPrimaryAddressType_Type = InetAddressType
_CeSctpAssocRemPrimaryAddressType_Object = MibTableColumn
ceSctpAssocRemPrimaryAddressType = _CeSctpAssocRemPrimaryAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 14),
    _CeSctpAssocRemPrimaryAddressType_Type()
)
ceSctpAssocRemPrimaryAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemPrimaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemPrimaryAddressType.setDescription("Internet type of primary destination IP address. - unknown (0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address different from IPv4 or IPv6. This value is used in this MIB for error conditions. - ipv4 (1): An IPv4 address as defined by the InetAddressIPv4 textual convention [RFC2851]. - ipv6 (2): An IPv6 address as defined by the InetAddressIPv6 textual convention [RFC2851].")
_CeSctpAssocRemPrimaryAddress_Type = InetAddress
_CeSctpAssocRemPrimaryAddress_Object = MibTableColumn
ceSctpAssocRemPrimaryAddress = _CeSctpAssocRemPrimaryAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 15),
    _CeSctpAssocRemPrimaryAddress_Type()
)
ceSctpAssocRemPrimaryAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemPrimaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemPrimaryAddress.setDescription("Primary destination IP address. An InetAddress value is always interpreted within the context of an InetAddressType value. This value will be filled in after INIT or INIT ACK messages have been received (when the primary path is selected by SCTP).")


class _CeSctpAssocCongestionLevels_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionLevels based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_CeSctpAssocCongestionLevels_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionLevels_Object = MibTableColumn
ceSctpAssocCongestionLevels = _CeSctpAssocCongestionLevels_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 16),
    _CeSctpAssocCongestionLevels_Type()
)
ceSctpAssocCongestionLevels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionLevels.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionLevels.setDescription("Number of supported congestion Levels.")


class _CeSctpAssocCongestionLevelsCur_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionLevelsCur based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )


_CeSctpAssocCongestionLevelsCur_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionLevelsCur_Object = MibTableColumn
ceSctpAssocCongestionLevelsCur = _CeSctpAssocCongestionLevelsCur_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 17),
    _CeSctpAssocCongestionLevelsCur_Type()
)
ceSctpAssocCongestionLevelsCur.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionLevelsCur.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionLevelsCur.setDescription("Current congestion level.")


class _CeSctpAssocCongestionAbate1_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionAbate1 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CeSctpAssocCongestionAbate1_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionAbate1_Object = MibTableColumn
ceSctpAssocCongestionAbate1 = _CeSctpAssocCongestionAbate1_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 18),
    _CeSctpAssocCongestionAbate1_Type()
)
ceSctpAssocCongestionAbate1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionAbate1.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionAbate1.setDescription("Threshold used to abate congestion level 1.")


class _CeSctpAssocCongestionAbate2_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionAbate2 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CeSctpAssocCongestionAbate2_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionAbate2_Object = MibTableColumn
ceSctpAssocCongestionAbate2 = _CeSctpAssocCongestionAbate2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 19),
    _CeSctpAssocCongestionAbate2_Type()
)
ceSctpAssocCongestionAbate2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionAbate2.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionAbate2.setDescription("Threshold used to abate congestion level 2.")


class _CeSctpAssocCongestionAbate3_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionAbate3 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CeSctpAssocCongestionAbate3_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionAbate3_Object = MibTableColumn
ceSctpAssocCongestionAbate3 = _CeSctpAssocCongestionAbate3_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 20),
    _CeSctpAssocCongestionAbate3_Type()
)
ceSctpAssocCongestionAbate3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionAbate3.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionAbate3.setDescription("Threshold used to abate congestion level 3.")


class _CeSctpAssocCongestionOnset1_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionOnset1 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CeSctpAssocCongestionOnset1_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionOnset1_Object = MibTableColumn
ceSctpAssocCongestionOnset1 = _CeSctpAssocCongestionOnset1_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 21),
    _CeSctpAssocCongestionOnset1_Type()
)
ceSctpAssocCongestionOnset1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionOnset1.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionOnset1.setDescription("Threshold used to mark onset of congestion level 1.")


class _CeSctpAssocCongestionOnset2_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionOnset2 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CeSctpAssocCongestionOnset2_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionOnset2_Object = MibTableColumn
ceSctpAssocCongestionOnset2 = _CeSctpAssocCongestionOnset2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 22),
    _CeSctpAssocCongestionOnset2_Type()
)
ceSctpAssocCongestionOnset2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionOnset2.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionOnset2.setDescription("Threshold used to mark onset of congestion level 2.")


class _CeSctpAssocCongestionOnset3_Type(Unsigned32):
    """Custom type ceSctpAssocCongestionOnset3 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CeSctpAssocCongestionOnset3_Type.__name__ = "Unsigned32"
_CeSctpAssocCongestionOnset3_Object = MibTableColumn
ceSctpAssocCongestionOnset3 = _CeSctpAssocCongestionOnset3_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 23),
    _CeSctpAssocCongestionOnset3_Type()
)
ceSctpAssocCongestionOnset3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionOnset3.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocCongestionOnset3.setDescription("Threshold used to mark onset of congestion level 3.")


class _CeSctpAssocInStreams_Type(Unsigned32):
    """Custom type ceSctpAssocInStreams based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CeSctpAssocInStreams_Type.__name__ = "Unsigned32"
_CeSctpAssocInStreams_Object = MibTableColumn
ceSctpAssocInStreams = _CeSctpAssocInStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 24),
    _CeSctpAssocInStreams_Type()
)
ceSctpAssocInStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocInStreams.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocInStreams.setDescription("Inbound Streams according to the negotiation at association start up. This parameter has to be read-only by the manager.")


class _CeSctpAssocOutStreams_Type(Unsigned32):
    """Custom type ceSctpAssocOutStreams based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CeSctpAssocOutStreams_Type.__name__ = "Unsigned32"
_CeSctpAssocOutStreams_Object = MibTableColumn
ceSctpAssocOutStreams = _CeSctpAssocOutStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 25),
    _CeSctpAssocOutStreams_Type()
)
ceSctpAssocOutStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocOutStreams.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocOutStreams.setDescription("Outbound Streams according to the negotiation at association start up. This parameter has to be read-only by the manager.")


class _CeSctpAssocMaxRetr_Type(Unsigned32):
    """Custom type ceSctpAssocMaxRetr based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32767),
    )


_CeSctpAssocMaxRetr_Type.__name__ = "Unsigned32"
_CeSctpAssocMaxRetr_Object = MibTableColumn
ceSctpAssocMaxRetr = _CeSctpAssocMaxRetr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 26),
    _CeSctpAssocMaxRetr_Type()
)
ceSctpAssocMaxRetr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocMaxRetr.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocMaxRetr.setDescription("The maximum number of data retransmissions. This value is specific for each association and the upper layer can be able to change it calling the appropriate primitives. This value has to be smaller than the addition of all the maximum number for all the paths (sctpAssocRemAddressMaxPathRetran). Recommended value: 10 attempts.")


class _CeSctpAssocMTU_Type(Unsigned32):
    """Custom type ceSctpAssocMTU based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CeSctpAssocMTU_Type.__name__ = "Unsigned32"
_CeSctpAssocMTU_Object = MibTableColumn
ceSctpAssocMTU = _CeSctpAssocMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 27),
    _CeSctpAssocMTU_Type()
)
ceSctpAssocMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocMTU.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocMTU.setUnits("bytes")
if mibBuilder.loadTexts:
    ceSctpAssocMTU.setDescription("The Maximum Transmission Size to be used by this association. The size will the smallest MTU size supported by any of the IP Addresses used by the association.")


class _CeSctpAssocLocRecWnd_Type(Unsigned32):
    """Custom type ceSctpAssocLocRecWnd based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CeSctpAssocLocRecWnd_Type.__name__ = "Unsigned32"
_CeSctpAssocLocRecWnd_Object = MibTableColumn
ceSctpAssocLocRecWnd = _CeSctpAssocLocRecWnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 28),
    _CeSctpAssocLocRecWnd_Type()
)
ceSctpAssocLocRecWnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWnd.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWnd.setUnits("bytes")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWnd.setDescription("The current local receive window size for this association.")


class _CeSctpAssocLocRecWndLowMark_Type(Unsigned32):
    """Custom type ceSctpAssocLocRecWndLowMark based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocLocRecWndLowMark_Type.__name__ = "Unsigned32"
_CeSctpAssocLocRecWndLowMark_Object = MibTableColumn
ceSctpAssocLocRecWndLowMark = _CeSctpAssocLocRecWndLowMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 29),
    _CeSctpAssocLocRecWndLowMark_Type()
)
ceSctpAssocLocRecWndLowMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWndLowMark.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWndLowMark.setUnits("bytes")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWndLowMark.setDescription("Low water mark for Local Receive Window Size.")
_CeSctpAssocLocRecWndZeroCnt_Type = Counter64
_CeSctpAssocLocRecWndZeroCnt_Object = MibTableColumn
ceSctpAssocLocRecWndZeroCnt = _CeSctpAssocLocRecWndZeroCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 30),
    _CeSctpAssocLocRecWndZeroCnt_Type()
)
ceSctpAssocLocRecWndZeroCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWndZeroCnt.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocRecWndZeroCnt.setDescription("Number of times the Local Receive window reached zero bytes.")


class _CeSctpAssocRemRecWnd_Type(Unsigned32):
    """Custom type ceSctpAssocRemRecWnd based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocRemRecWnd_Type.__name__ = "Unsigned32"
_CeSctpAssocRemRecWnd_Object = MibTableColumn
ceSctpAssocRemRecWnd = _CeSctpAssocRemRecWnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 31),
    _CeSctpAssocRemRecWnd_Type()
)
ceSctpAssocRemRecWnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWnd.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWnd.setUnits("bytes")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWnd.setDescription("The Remote Receive Window Size for this association.")


class _CeSctpAssocRemRecWndLowMark_Type(Unsigned32):
    """Custom type ceSctpAssocRemRecWndLowMark based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocRemRecWndLowMark_Type.__name__ = "Unsigned32"
_CeSctpAssocRemRecWndLowMark_Object = MibTableColumn
ceSctpAssocRemRecWndLowMark = _CeSctpAssocRemRecWndLowMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 32),
    _CeSctpAssocRemRecWndLowMark_Type()
)
ceSctpAssocRemRecWndLowMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWndLowMark.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWndLowMark.setUnits("bytes")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWndLowMark.setDescription("Low water mark for Remote Receive Window Size.")
_CeSctpAssocRemRecWndZeroCnt_Type = Counter64
_CeSctpAssocRemRecWndZeroCnt_Object = MibTableColumn
ceSctpAssocRemRecWndZeroCnt = _CeSctpAssocRemRecWndZeroCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 33),
    _CeSctpAssocRemRecWndZeroCnt_Type()
)
ceSctpAssocRemRecWndZeroCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWndZeroCnt.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemRecWndZeroCnt.setDescription("Number of times the Remote Receive window reached zero bytes.")


class _CeSctpAssocULPDatagramsQueued_Type(Unsigned32):
    """Custom type ceSctpAssocULPDatagramsQueued based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocULPDatagramsQueued_Type.__name__ = "Unsigned32"
_CeSctpAssocULPDatagramsQueued_Object = MibTableColumn
ceSctpAssocULPDatagramsQueued = _CeSctpAssocULPDatagramsQueued_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 34),
    _CeSctpAssocULPDatagramsQueued_Type()
)
ceSctpAssocULPDatagramsQueued.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocULPDatagramsQueued.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocULPDatagramsQueued.setUnits("DataGrams")
if mibBuilder.loadTexts:
    ceSctpAssocULPDatagramsQueued.setDescription("Number of data grams waiting to be sent.")


class _CeSctpAssocULPDatagramsQueuedHigh_Type(Unsigned32):
    """Custom type ceSctpAssocULPDatagramsQueuedHigh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocULPDatagramsQueuedHigh_Type.__name__ = "Unsigned32"
_CeSctpAssocULPDatagramsQueuedHigh_Object = MibTableColumn
ceSctpAssocULPDatagramsQueuedHigh = _CeSctpAssocULPDatagramsQueuedHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 35),
    _CeSctpAssocULPDatagramsQueuedHigh_Type()
)
ceSctpAssocULPDatagramsQueuedHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocULPDatagramsQueuedHigh.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocULPDatagramsQueuedHigh.setUnits("DataGrams")
if mibBuilder.loadTexts:
    ceSctpAssocULPDatagramsQueuedHigh.setDescription("High water mark for data grams waiting to be sent.")
_CeSctpAssocChecksumErrorCounter_Type = Counter64
_CeSctpAssocChecksumErrorCounter_Object = MibTableColumn
ceSctpAssocChecksumErrorCounter = _CeSctpAssocChecksumErrorCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 36),
    _CeSctpAssocChecksumErrorCounter_Type()
)
ceSctpAssocChecksumErrorCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChecksumErrorCounter.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChecksumErrorCounter.setDescription("Number of SCTP packets received from the peers with an invalid checksum.")
_CeSctpAssocBytesSent_Type = Counter64
_CeSctpAssocBytesSent_Object = MibTableColumn
ceSctpAssocBytesSent = _CeSctpAssocBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 37),
    _CeSctpAssocBytesSent_Type()
)
ceSctpAssocBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocBytesSent.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocBytesSent.setDescription("Number of bytes sent by this association.")
_CeSctpAssocBytesRec_Type = Counter64
_CeSctpAssocBytesRec_Object = MibTableColumn
ceSctpAssocBytesRec = _CeSctpAssocBytesRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 38),
    _CeSctpAssocBytesRec_Type()
)
ceSctpAssocBytesRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocBytesRec.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocBytesRec.setDescription("Number of bytes received by this association.")
_CeSctpAssocChunksDiscarded_Type = Counter64
_CeSctpAssocChunksDiscarded_Object = MibTableColumn
ceSctpAssocChunksDiscarded = _CeSctpAssocChunksDiscarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 39),
    _CeSctpAssocChunksDiscarded_Type()
)
ceSctpAssocChunksDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksDiscarded.setDescription("Total number of Chucks discarded by this association.")
_CeSctpAssocChunksRec_Type = Counter64
_CeSctpAssocChunksRec_Object = MibTableColumn
ceSctpAssocChunksRec = _CeSctpAssocChunksRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 40),
    _CeSctpAssocChunksRec_Type()
)
ceSctpAssocChunksRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRec.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRec.setDescription("Total number of Chucks received by this association.")
_CeSctpAssocChunksRecControl_Type = Counter64
_CeSctpAssocChunksRecControl_Object = MibTableColumn
ceSctpAssocChunksRecControl = _CeSctpAssocChunksRecControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 41),
    _CeSctpAssocChunksRecControl_Type()
)
ceSctpAssocChunksRecControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecControl.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecControl.setDescription("Number of control Chucks received by this association.")
_CeSctpAssocChunksRecOrdered_Type = Counter64
_CeSctpAssocChunksRecOrdered_Object = MibTableColumn
ceSctpAssocChunksRecOrdered = _CeSctpAssocChunksRecOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 42),
    _CeSctpAssocChunksRecOrdered_Type()
)
ceSctpAssocChunksRecOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecOrdered.setDescription("Number of Chucks received by this association where order is required.")
_CeSctpAssocChunksRecUnOrdered_Type = Counter64
_CeSctpAssocChunksRecUnOrdered_Object = MibTableColumn
ceSctpAssocChunksRecUnOrdered = _CeSctpAssocChunksRecUnOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 43),
    _CeSctpAssocChunksRecUnOrdered_Type()
)
ceSctpAssocChunksRecUnOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecUnOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecUnOrdered.setDescription("Number of Chucks received by this association where order is not required.")
_CeSctpAssocChunksRecOutOrder_Type = Counter64
_CeSctpAssocChunksRecOutOrder_Object = MibTableColumn
ceSctpAssocChunksRecOutOrder = _CeSctpAssocChunksRecOutOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 44),
    _CeSctpAssocChunksRecOutOrder_Type()
)
ceSctpAssocChunksRecOutOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecOutOrder.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksRecOutOrder.setDescription("Number of Chucks received out of order by this association.")
_CeSctpAssocChunksReTrans_Type = Counter64
_CeSctpAssocChunksReTrans_Object = MibTableColumn
ceSctpAssocChunksReTrans = _CeSctpAssocChunksReTrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 45),
    _CeSctpAssocChunksReTrans_Type()
)
ceSctpAssocChunksReTrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksReTrans.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksReTrans.setDescription("Total number of Chucks retransmitted by this association.")
_CeSctpAssocChunksSent_Type = Counter64
_CeSctpAssocChunksSent_Object = MibTableColumn
ceSctpAssocChunksSent = _CeSctpAssocChunksSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 46),
    _CeSctpAssocChunksSent_Type()
)
ceSctpAssocChunksSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSent.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSent.setDescription("Total number of Chucks sent by this association.")
_CeSctpAssocChunksSentControl_Type = Counter64
_CeSctpAssocChunksSentControl_Object = MibTableColumn
ceSctpAssocChunksSentControl = _CeSctpAssocChunksSentControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 47),
    _CeSctpAssocChunksSentControl_Type()
)
ceSctpAssocChunksSentControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSentControl.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSentControl.setDescription("Number of control Chucks sent by this association.")
_CeSctpAssocChunksSentOrdered_Type = Counter64
_CeSctpAssocChunksSentOrdered_Object = MibTableColumn
ceSctpAssocChunksSentOrdered = _CeSctpAssocChunksSentOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 48),
    _CeSctpAssocChunksSentOrdered_Type()
)
ceSctpAssocChunksSentOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSentOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSentOrdered.setDescription("Number of Chucks sent by this association where order is required.")
_CeSctpAssocChunksSentUnOrdered_Type = Counter64
_CeSctpAssocChunksSentUnOrdered_Object = MibTableColumn
ceSctpAssocChunksSentUnOrdered = _CeSctpAssocChunksSentUnOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 49),
    _CeSctpAssocChunksSentUnOrdered_Type()
)
ceSctpAssocChunksSentUnOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSentUnOrdered.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocChunksSentUnOrdered.setDescription("Number of Chucks sent by this association where order is not required.")
_CeSctpAssocDatagramsRec_Type = Counter64
_CeSctpAssocDatagramsRec_Object = MibTableColumn
ceSctpAssocDatagramsRec = _CeSctpAssocDatagramsRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 50),
    _CeSctpAssocDatagramsRec_Type()
)
ceSctpAssocDatagramsRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocDatagramsRec.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocDatagramsRec.setDescription("Number of packets received by this association.")
_CeSctpAssocDatagramsSent_Type = Counter64
_CeSctpAssocDatagramsSent_Object = MibTableColumn
ceSctpAssocDatagramsSent = _CeSctpAssocDatagramsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 51),
    _CeSctpAssocDatagramsSent_Type()
)
ceSctpAssocDatagramsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocDatagramsSent.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocDatagramsSent.setDescription("Number of packets sent by this association.")
_CeSctpAssocRowStatus_Type = RowStatus
_CeSctpAssocRowStatus_Object = MibTableColumn
ceSctpAssocRowStatus = _CeSctpAssocRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 1, 1, 52),
    _CeSctpAssocRowStatus_Type()
)
ceSctpAssocRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. A row in this table will be created after creating the TCB in both sides of the association. The creation of this row implies the creation of at least another row (depending on the number of local and remote addresses) in the tables sctpAssocLocalAddressTable and sctpAssocRemAddressTable. A row is deleted in sctpAssocTable when an association turns down (i.e., when the TCB is deleted according to [sctp] in both sides of the association). The deletion of a row in sctpAssocTable implies the deletion of the tables related to this association (sctpAssocLocalAddressTable and sctpAssocRemAddressTable). Also, a row is deleted in sctpAssocTable when a set operation is received from the manager with destroy option.")
_CeSctpAssocLocalAddressTable_Object = MibTable
ceSctpAssocLocalAddressTable = _CeSctpAssocLocalAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressTable.setDescription("Expanded table of ceSctpAssocTable based on the AssocId index. It shows several interesting data for each local address which takes part in this association.")
_CeSctpAssocLocalAddressEntry_Object = MibTableRow
ceSctpAssocLocalAddressEntry = _CeSctpAssocLocalAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 2, 1)
)
ceSctpAssocLocalAddressEntry.setIndexNames(
    (0, "CISCO-SCTP-MIB", "ceSctpAssocId"),
    (0, "CISCO-SCTP-MIB", "ceSctpAssocLocalAddressIPType"),
    (0, "CISCO-SCTP-MIB", "ceSctpAssocLocalAddressIP"),
)
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressEntry.setDescription("Local information about the available addresses.")
_CeSctpAssocLocalAddressIPType_Type = InetAddressType
_CeSctpAssocLocalAddressIPType_Object = MibTableColumn
ceSctpAssocLocalAddressIPType = _CeSctpAssocLocalAddressIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 2, 1, 1),
    _CeSctpAssocLocalAddressIPType_Type()
)
ceSctpAssocLocalAddressIPType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressIPType.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressIPType.setDescription("Internet type of local IP address used for this association. - unknown (0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address different from IPv4 or IPv6. This value is used in this MIB for error conditions. - ipv4 (1): An IPv4 address as defined by the InetAddressIPv4 textual convention [RFC2851]. - ipv6 (2): An IPv6 address as defined by the InetAddressIPv6 textual convention [RFC2851].")
_CeSctpAssocLocalAddressIP_Type = InetAddress
_CeSctpAssocLocalAddressIP_Object = MibTableColumn
ceSctpAssocLocalAddressIP = _CeSctpAssocLocalAddressIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 2, 1, 2),
    _CeSctpAssocLocalAddressIP_Type()
)
ceSctpAssocLocalAddressIP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressIP.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressIP.setDescription("The value of a local IP address available for this association. An InetAddress value is always interpreted within the context of an InetAddressType value. If SCTP are using DNS names, the mapping to IP address-es will be done at reception of INIT or INIT_ACK messages.")
_CeSctpAssocLocalAddressRowStatus_Type = RowStatus
_CeSctpAssocLocalAddressRowStatus_Object = MibTableColumn
ceSctpAssocLocalAddressRowStatus = _CeSctpAssocLocalAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 2, 1, 3),
    _CeSctpAssocLocalAddressRowStatus_Type()
)
ceSctpAssocLocalAddressRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocLocalAddressRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. A row in this table will be created per local IP address defined for this association. The creation takes part when a new row in the sctpAssocTable is created or when a new IP address is added in the local interface (if this function is enabled by the SCTP layer). A row in this table will be deleted per local IP address reserved for the association when the corresponding row in sctpAssocTable is deleted or when an IP address is removed from the local interface (if this function is enabled by the SCTP layer).")
_CeSctpAssocRemAddressTable_Object = MibTable
ceSctpAssocRemAddressTable = _CeSctpAssocRemAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressTable.setDescription("Expanded table of ceSctpAssocTable based on the AssocId index. It shows several interesting data for each remote peer IP address which is used in this association.")
_CeSctpAssocRemAddressEntry_Object = MibTableRow
ceSctpAssocRemAddressEntry = _CeSctpAssocRemAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1)
)
ceSctpAssocRemAddressEntry.setIndexNames(
    (0, "CISCO-SCTP-MIB", "ceSctpAssocId"),
    (0, "CISCO-SCTP-MIB", "ceSctpAssocRemAddressIPType"),
    (0, "CISCO-SCTP-MIB", "ceSctpAssocRemAddressIP"),
)
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressEntry.setDescription("Information about THE most important variables for every remote IP address ")
_CeSctpAssocRemAddressIPType_Type = InetAddressType
_CeSctpAssocRemAddressIPType_Object = MibTableColumn
ceSctpAssocRemAddressIPType = _CeSctpAssocRemAddressIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 1),
    _CeSctpAssocRemAddressIPType_Type()
)
ceSctpAssocRemAddressIPType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressIPType.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressIPType.setDescription("Internet type of a remote IP address available for this association. - unknown (0) An unknown address type. This value MUST be used if the value of the corresponding InetAddress object is a zero-length string. It may also be used to indicate an IP address different from IPv4 or IPv6. This value is used in this MIB for error conditions. - ipv4 (1): An IPv4 address as defined by the InetAddressIPv4 textual convention [RFC2851]. - ipv6 (2): An IPv6 address as defined by the InetAddressIPv6 textual convention [RFC2851].")
_CeSctpAssocRemAddressIP_Type = InetAddress
_CeSctpAssocRemAddressIP_Object = MibTableColumn
ceSctpAssocRemAddressIP = _CeSctpAssocRemAddressIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 2),
    _CeSctpAssocRemAddressIP_Type()
)
ceSctpAssocRemAddressIP.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressIP.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressIP.setDescription("The value of a remote IP address available for this association. An InetAddress value is always interpreted within the context of an InetAddressType value.")


class _CeSctpAssocRemAddressStatus_Type(Integer32):
    """Custom type ceSctpAssocRemAddressStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 0),
          ("inactive", 1),
          ("failed", 2))
    )


_CeSctpAssocRemAddressStatus_Type.__name__ = "Integer32"
_CeSctpAssocRemAddressStatus_Object = MibTableColumn
ceSctpAssocRemAddressStatus = _CeSctpAssocRemAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 3),
    _CeSctpAssocRemAddressStatus_Type()
)
ceSctpAssocRemAddressStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressStatus.setDescription("The current status of the remote transport address, according to [SCTP]. active - Destination is alive and active inActive - Destination used as source address only failed - Destination has failed")


class _CeSctpAssocRemAddressRTO_Type(Unsigned32):
    """Custom type ceSctpAssocRemAddressRTO based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocRemAddressRTO_Type.__name__ = "Unsigned32"
_CeSctpAssocRemAddressRTO_Object = MibTableColumn
ceSctpAssocRemAddressRTO = _CeSctpAssocRemAddressRTO_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 4),
    _CeSctpAssocRemAddressRTO_Type()
)
ceSctpAssocRemAddressRTO.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRTO.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRTO.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRTO.setDescription("The current Retransmision Time-Out. T3-rtx timer as defined in the protocol SCTP.")


class _CeSctpAssocRemAddressHtBtFlag_Type(Integer32):
    """Custom type ceSctpAssocRemAddressHtBtFlag based on Integer32"""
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


_CeSctpAssocRemAddressHtBtFlag_Type.__name__ = "Integer32"
_CeSctpAssocRemAddressHtBtFlag_Object = MibTableColumn
ceSctpAssocRemAddressHtBtFlag = _CeSctpAssocRemAddressHtBtFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 5),
    _CeSctpAssocRemAddressHtBtFlag_Type()
)
ceSctpAssocRemAddressHtBtFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressHtBtFlag.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressHtBtFlag.setDescription("The optional Heartbeat associated to one destination transport address could be active or not (value equal to 1 or 0, respectively). An active destination transport address is the one considered available by a peer endpoint for receiving SCTP packets, as it is described in [sctp].")


class _CeSctpAssocRemAddressHtBtTime_Type(Unsigned32):
    """Custom type ceSctpAssocRemAddressHtBtTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocRemAddressHtBtTime_Type.__name__ = "Unsigned32"
_CeSctpAssocRemAddressHtBtTime_Object = MibTableColumn
ceSctpAssocRemAddressHtBtTime = _CeSctpAssocRemAddressHtBtTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 6),
    _CeSctpAssocRemAddressHtBtTime_Type()
)
ceSctpAssocRemAddressHtBtTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressHtBtTime.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressHtBtTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressHtBtTime.setDescription("The current heartbeat time-out. The recommended default value is 30000 milliseconds.")


class _CeSctpAssocRemAddressMaxRetran_Type(Unsigned32):
    """Custom type ceSctpAssocRemAddressMaxRetran based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocRemAddressMaxRetran_Type.__name__ = "Unsigned32"
_CeSctpAssocRemAddressMaxRetran_Object = MibTableColumn
ceSctpAssocRemAddressMaxRetran = _CeSctpAssocRemAddressMaxRetran_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 7),
    _CeSctpAssocRemAddressMaxRetran_Type()
)
ceSctpAssocRemAddressMaxRetran.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressMaxRetran.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressMaxRetran.setDescription("Maximum number of DATA retransmissions allowed to a remote IP address before it is considered inactive, as defined in [sctp]. Recommended value 5 attempts.")
_CeSctpAssocRemAddressRetransCnt_Type = Counter64
_CeSctpAssocRemAddressRetransCnt_Object = MibTableColumn
ceSctpAssocRemAddressRetransCnt = _CeSctpAssocRemAddressRetransCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 8),
    _CeSctpAssocRemAddressRetransCnt_Type()
)
ceSctpAssocRemAddressRetransCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRetransCnt.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRetransCnt.setDescription("Number of DATA retransmissions as defined in [sctp].")


class _CeSctpAssocRemAddressSRTT_Type(Unsigned32):
    """Custom type ceSctpAssocRemAddressSRTT based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CeSctpAssocRemAddressSRTT_Type.__name__ = "Unsigned32"
_CeSctpAssocRemAddressSRTT_Object = MibTableColumn
ceSctpAssocRemAddressSRTT = _CeSctpAssocRemAddressSRTT_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 9),
    _CeSctpAssocRemAddressSRTT_Type()
)
ceSctpAssocRemAddressSRTT.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressSRTT.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressSRTT.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressSRTT.setDescription("Smoothed Round Trip Time in milliseconds.")
_CeSctpAssocRemAddressRowStatus_Type = RowStatus
_CeSctpAssocRemAddressRowStatus_Object = MibTableColumn
ceSctpAssocRemAddressRowStatus = _CeSctpAssocRemAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 1, 2, 3, 1, 10),
    _CeSctpAssocRemAddressRowStatus_Type()
)
ceSctpAssocRemAddressRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocRemAddressRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. A row in this table will be created per remote IP address defined for this association. The creation takes part when a new row in the sctpAssocTable is created or when a new IP address is added in the remote interface (if this function is enabled by the SCTP layer). A row in this table will be deleted per remote IP address reserved for the association when the corresponding row in sctpAssocTable is deleted or when an IP address is removed from the local interface (if this function is enabled by the SCTP layer).")
_CeSctpConformance_ObjectIdentity = ObjectIdentity
ceSctpConformance = _CeSctpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2)
)
_CeSctpGroups_ObjectIdentity = ObjectIdentity
ceSctpGroups = _CeSctpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 1)
)
_CeSctpCompliances_ObjectIdentity = ObjectIdentity
ceSctpCompliances = _CeSctpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 2)
)

# Managed Objects groups

ceSctpGeneralVariablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 1, 1)
)
ceSctpGeneralVariablesGroup.setObjects(
      *(("CISCO-SCTP-MIB", "ceSctpRtoAlgorithm"),
        ("CISCO-SCTP-MIB", "ceSctpMaxAssociations"))
)
if mibBuilder.loadTexts:
    ceSctpGeneralVariablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpGeneralVariablesGroup.setDescription("The sctp group of objects providing for management of SCTP entities. Common parameters for the protocol.")

ceSctpStateStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 1, 2)
)
ceSctpStateStatGroup.setObjects(
      *(("CISCO-SCTP-MIB", "ceSctpCurrEstab"),
        ("CISCO-SCTP-MIB", "ceSctpActiveEstab"),
        ("CISCO-SCTP-MIB", "ceSctpPassiveEstab"),
        ("CISCO-SCTP-MIB", "ceSctpAborted"),
        ("CISCO-SCTP-MIB", "ceSctpShutdowns"))
)
if mibBuilder.loadTexts:
    ceSctpStateStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpStateStatGroup.setDescription("The sctp group of objects to control state changes in the SCTP protocol.")

ceSctpOtherStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 1, 3)
)
ceSctpOtherStatGroup.setObjects(
      *(("CISCO-SCTP-MIB", "ceSctpStatBytesRec"),
        ("CISCO-SCTP-MIB", "ceSctpStatBytesSent"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksDiscard"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksSent"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksSentControl"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksSentOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksSentUnOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksRec"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksRecControl"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksRecOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksRecUnOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpStatChunksReTrans"),
        ("CISCO-SCTP-MIB", "ceSctpStatDatagramsRec"),
        ("CISCO-SCTP-MIB", "ceSctpStatDatagramsSent"),
        ("CISCO-SCTP-MIB", "ceSctpStatFragmentedUsrMessages"),
        ("CISCO-SCTP-MIB", "ceSctpStatReassembledUsrMessages"),
        ("CISCO-SCTP-MIB", "ceSctpStatOutOfBlue"),
        ("CISCO-SCTP-MIB", "ceSctpStatT1expired"),
        ("CISCO-SCTP-MIB", "ceSctpStatT2expired"))
)
if mibBuilder.loadTexts:
    ceSctpOtherStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpOtherStatGroup.setDescription("The sctp group of objects providing for management of SCTP general statistics.")

ceSctpAssocTablesVariablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 1, 4)
)
ceSctpAssocTablesVariablesGroup.setObjects(
      *(("CISCO-SCTP-MIB", "ceSctpAssocState"),
        ("CISCO-SCTP-MIB", "ceSctpAssocUpTime"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRtoMin"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRtoMax"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRtoInitial"),
        ("CISCO-SCTP-MIB", "ceSctpAssocValCookieLife"),
        ("CISCO-SCTP-MIB", "ceSctpAssocMaxInitRetr"),
        ("CISCO-SCTP-MIB", "ceSctpAssocInitialT1"),
        ("CISCO-SCTP-MIB", "ceSctpAssocInitialT2"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemHostName"),
        ("CISCO-SCTP-MIB", "ceSctpAssocLocalSCTPPort"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemSCTPPort"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemPrimaryAddressType"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemPrimaryAddress"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionLevels"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionLevelsCur"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionAbate1"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionAbate2"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionAbate3"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionOnset1"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionOnset2"),
        ("CISCO-SCTP-MIB", "ceSctpAssocCongestionOnset3"),
        ("CISCO-SCTP-MIB", "ceSctpAssocInStreams"),
        ("CISCO-SCTP-MIB", "ceSctpAssocOutStreams"),
        ("CISCO-SCTP-MIB", "ceSctpAssocMaxRetr"),
        ("CISCO-SCTP-MIB", "ceSctpAssocMTU"),
        ("CISCO-SCTP-MIB", "ceSctpAssocLocRecWnd"),
        ("CISCO-SCTP-MIB", "ceSctpAssocLocRecWndLowMark"),
        ("CISCO-SCTP-MIB", "ceSctpAssocLocRecWndZeroCnt"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemRecWnd"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemRecWndLowMark"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemRecWndZeroCnt"),
        ("CISCO-SCTP-MIB", "ceSctpAssocULPDatagramsQueued"),
        ("CISCO-SCTP-MIB", "ceSctpAssocULPDatagramsQueuedHigh"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChecksumErrorCounter"),
        ("CISCO-SCTP-MIB", "ceSctpAssocBytesRec"),
        ("CISCO-SCTP-MIB", "ceSctpAssocBytesSent"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksDiscarded"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksRec"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksRecControl"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksRecOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksRecUnOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksRecOutOrder"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksReTrans"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksSent"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksSentControl"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksSentOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpAssocChunksSentUnOrdered"),
        ("CISCO-SCTP-MIB", "ceSctpAssocDatagramsRec"),
        ("CISCO-SCTP-MIB", "ceSctpAssocDatagramsSent"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRowStatus"),
        ("CISCO-SCTP-MIB", "ceSctpAssocLocalAddressRowStatus"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressStatus"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressRTO"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressHtBtFlag"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressHtBtTime"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressMaxRetran"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressSRTT"),
        ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressRowStatus"))
)
if mibBuilder.loadTexts:
    ceSctpAssocTablesVariablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocTablesVariablesGroup.setDescription("The sctp group of objects to manage specific local and remote SCTP variables (local and remote tables).")

ceSctpAssocStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 1, 5)
)
ceSctpAssocStatGroup.setObjects(
    ("CISCO-SCTP-MIB", "ceSctpAssocRemAddressRetransCnt")
)
if mibBuilder.loadTexts:
    ceSctpAssocStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceSctpAssocStatGroup.setDescription("The sctp group of objects to manage SCTP statistics related to the remote endpoint.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ceSctpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 74, 2, 2, 1)
)
ceSctpCompliance.setObjects(
      *(("CISCO-SCTP-MIB", "ceSctpGeneralVariablesGroup"),
        ("CISCO-SCTP-MIB", "ceSctpAssocTablesVariablesGroup"),
        ("CISCO-SCTP-MIB", "ceSctpStateStatGroup"),
        ("CISCO-SCTP-MIB", "ceSctpOtherStatGroup"),
        ("CISCO-SCTP-MIB", "ceSctpAssocStatGroup"))
)
if mibBuilder.loadTexts:
    ceSctpCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceSctpCompliance.setDescription("The compliance statement for SNMPv3 entities which implement SCTP.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SCTP-MIB",
    **{"InetAddressType": InetAddressType,
       "InetAddress": InetAddress,
       "ceSctpMIB": ceSctpMIB,
       "ceSctpObjects": ceSctpObjects,
       "ceSctpScalars": ceSctpScalars,
       "ceSctpRtoAlgorithm": ceSctpRtoAlgorithm,
       "ceSctpMaxAssociations": ceSctpMaxAssociations,
       "ceSctpCurrEstab": ceSctpCurrEstab,
       "ceSctpActiveEstab": ceSctpActiveEstab,
       "ceSctpPassiveEstab": ceSctpPassiveEstab,
       "ceSctpAborted": ceSctpAborted,
       "ceSctpShutdowns": ceSctpShutdowns,
       "ceSctpStatBytesRec": ceSctpStatBytesRec,
       "ceSctpStatBytesSent": ceSctpStatBytesSent,
       "ceSctpStatChunksDiscard": ceSctpStatChunksDiscard,
       "ceSctpStatChunksSent": ceSctpStatChunksSent,
       "ceSctpStatChunksSentControl": ceSctpStatChunksSentControl,
       "ceSctpStatChunksSentOrdered": ceSctpStatChunksSentOrdered,
       "ceSctpStatChunksSentUnOrdered": ceSctpStatChunksSentUnOrdered,
       "ceSctpStatChunksRec": ceSctpStatChunksRec,
       "ceSctpStatChunksRecControl": ceSctpStatChunksRecControl,
       "ceSctpStatChunksRecOrdered": ceSctpStatChunksRecOrdered,
       "ceSctpStatChunksRecUnOrdered": ceSctpStatChunksRecUnOrdered,
       "ceSctpStatDatagramsRec": ceSctpStatDatagramsRec,
       "ceSctpStatDatagramsSent": ceSctpStatDatagramsSent,
       "ceSctpStatFragmentedUsrMessages": ceSctpStatFragmentedUsrMessages,
       "ceSctpStatReassembledUsrMessages": ceSctpStatReassembledUsrMessages,
       "ceSctpStatChunksReTrans": ceSctpStatChunksReTrans,
       "ceSctpStatOutOfBlue": ceSctpStatOutOfBlue,
       "ceSctpStatT1expired": ceSctpStatT1expired,
       "ceSctpStatT2expired": ceSctpStatT2expired,
       "ceSctpTables": ceSctpTables,
       "ceSctpAssocTable": ceSctpAssocTable,
       "ceSctpAssocEntry": ceSctpAssocEntry,
       "ceSctpAssocId": ceSctpAssocId,
       "ceSctpAssocState": ceSctpAssocState,
       "ceSctpAssocUpTime": ceSctpAssocUpTime,
       "ceSctpAssocRtoMin": ceSctpAssocRtoMin,
       "ceSctpAssocRtoMax": ceSctpAssocRtoMax,
       "ceSctpAssocRtoInitial": ceSctpAssocRtoInitial,
       "ceSctpAssocValCookieLife": ceSctpAssocValCookieLife,
       "ceSctpAssocMaxInitRetr": ceSctpAssocMaxInitRetr,
       "ceSctpAssocInitialT1": ceSctpAssocInitialT1,
       "ceSctpAssocInitialT2": ceSctpAssocInitialT2,
       "ceSctpAssocRemHostName": ceSctpAssocRemHostName,
       "ceSctpAssocLocalSCTPPort": ceSctpAssocLocalSCTPPort,
       "ceSctpAssocRemSCTPPort": ceSctpAssocRemSCTPPort,
       "ceSctpAssocRemPrimaryAddressType": ceSctpAssocRemPrimaryAddressType,
       "ceSctpAssocRemPrimaryAddress": ceSctpAssocRemPrimaryAddress,
       "ceSctpAssocCongestionLevels": ceSctpAssocCongestionLevels,
       "ceSctpAssocCongestionLevelsCur": ceSctpAssocCongestionLevelsCur,
       "ceSctpAssocCongestionAbate1": ceSctpAssocCongestionAbate1,
       "ceSctpAssocCongestionAbate2": ceSctpAssocCongestionAbate2,
       "ceSctpAssocCongestionAbate3": ceSctpAssocCongestionAbate3,
       "ceSctpAssocCongestionOnset1": ceSctpAssocCongestionOnset1,
       "ceSctpAssocCongestionOnset2": ceSctpAssocCongestionOnset2,
       "ceSctpAssocCongestionOnset3": ceSctpAssocCongestionOnset3,
       "ceSctpAssocInStreams": ceSctpAssocInStreams,
       "ceSctpAssocOutStreams": ceSctpAssocOutStreams,
       "ceSctpAssocMaxRetr": ceSctpAssocMaxRetr,
       "ceSctpAssocMTU": ceSctpAssocMTU,
       "ceSctpAssocLocRecWnd": ceSctpAssocLocRecWnd,
       "ceSctpAssocLocRecWndLowMark": ceSctpAssocLocRecWndLowMark,
       "ceSctpAssocLocRecWndZeroCnt": ceSctpAssocLocRecWndZeroCnt,
       "ceSctpAssocRemRecWnd": ceSctpAssocRemRecWnd,
       "ceSctpAssocRemRecWndLowMark": ceSctpAssocRemRecWndLowMark,
       "ceSctpAssocRemRecWndZeroCnt": ceSctpAssocRemRecWndZeroCnt,
       "ceSctpAssocULPDatagramsQueued": ceSctpAssocULPDatagramsQueued,
       "ceSctpAssocULPDatagramsQueuedHigh": ceSctpAssocULPDatagramsQueuedHigh,
       "ceSctpAssocChecksumErrorCounter": ceSctpAssocChecksumErrorCounter,
       "ceSctpAssocBytesSent": ceSctpAssocBytesSent,
       "ceSctpAssocBytesRec": ceSctpAssocBytesRec,
       "ceSctpAssocChunksDiscarded": ceSctpAssocChunksDiscarded,
       "ceSctpAssocChunksRec": ceSctpAssocChunksRec,
       "ceSctpAssocChunksRecControl": ceSctpAssocChunksRecControl,
       "ceSctpAssocChunksRecOrdered": ceSctpAssocChunksRecOrdered,
       "ceSctpAssocChunksRecUnOrdered": ceSctpAssocChunksRecUnOrdered,
       "ceSctpAssocChunksRecOutOrder": ceSctpAssocChunksRecOutOrder,
       "ceSctpAssocChunksReTrans": ceSctpAssocChunksReTrans,
       "ceSctpAssocChunksSent": ceSctpAssocChunksSent,
       "ceSctpAssocChunksSentControl": ceSctpAssocChunksSentControl,
       "ceSctpAssocChunksSentOrdered": ceSctpAssocChunksSentOrdered,
       "ceSctpAssocChunksSentUnOrdered": ceSctpAssocChunksSentUnOrdered,
       "ceSctpAssocDatagramsRec": ceSctpAssocDatagramsRec,
       "ceSctpAssocDatagramsSent": ceSctpAssocDatagramsSent,
       "ceSctpAssocRowStatus": ceSctpAssocRowStatus,
       "ceSctpAssocLocalAddressTable": ceSctpAssocLocalAddressTable,
       "ceSctpAssocLocalAddressEntry": ceSctpAssocLocalAddressEntry,
       "ceSctpAssocLocalAddressIPType": ceSctpAssocLocalAddressIPType,
       "ceSctpAssocLocalAddressIP": ceSctpAssocLocalAddressIP,
       "ceSctpAssocLocalAddressRowStatus": ceSctpAssocLocalAddressRowStatus,
       "ceSctpAssocRemAddressTable": ceSctpAssocRemAddressTable,
       "ceSctpAssocRemAddressEntry": ceSctpAssocRemAddressEntry,
       "ceSctpAssocRemAddressIPType": ceSctpAssocRemAddressIPType,
       "ceSctpAssocRemAddressIP": ceSctpAssocRemAddressIP,
       "ceSctpAssocRemAddressStatus": ceSctpAssocRemAddressStatus,
       "ceSctpAssocRemAddressRTO": ceSctpAssocRemAddressRTO,
       "ceSctpAssocRemAddressHtBtFlag": ceSctpAssocRemAddressHtBtFlag,
       "ceSctpAssocRemAddressHtBtTime": ceSctpAssocRemAddressHtBtTime,
       "ceSctpAssocRemAddressMaxRetran": ceSctpAssocRemAddressMaxRetran,
       "ceSctpAssocRemAddressRetransCnt": ceSctpAssocRemAddressRetransCnt,
       "ceSctpAssocRemAddressSRTT": ceSctpAssocRemAddressSRTT,
       "ceSctpAssocRemAddressRowStatus": ceSctpAssocRemAddressRowStatus,
       "ceSctpConformance": ceSctpConformance,
       "ceSctpGroups": ceSctpGroups,
       "ceSctpGeneralVariablesGroup": ceSctpGeneralVariablesGroup,
       "ceSctpStateStatGroup": ceSctpStateStatGroup,
       "ceSctpOtherStatGroup": ceSctpOtherStatGroup,
       "ceSctpAssocTablesVariablesGroup": ceSctpAssocTablesVariablesGroup,
       "ceSctpAssocStatGroup": ceSctpAssocStatGroup,
       "ceSctpCompliances": ceSctpCompliances,
       "ceSctpCompliance": ceSctpCompliance}
)
