# SNMP MIB module (CISCO-IETF-SCTP-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-SCTP-EXT-MIB.my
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

(cSctpAssocEntry,
 cSctpAssocRemAddressEntry,
 cSctpAssocRemAddressStatus) = mibBuilder.importSymbols(
    "CISCO-IETF-SCTP-MIB",
    "cSctpAssocEntry",
    "cSctpAssocRemAddressEntry",
    "cSctpAssocRemAddressStatus")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cSctpExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76)
)
if mibBuilder.loadTexts:
    cSctpExtMIB.setRevisions(
        ("2001-11-09 00:00",
         "2001-08-27 00:00")
    )
if mibBuilder.loadTexts:
    cSctpExtMIB.setLastUpdated("200111090000Z")
if mibBuilder.loadTexts:
    cSctpExtMIB.setOrganization(" ")
if mibBuilder.loadTexts:
    cSctpExtMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sctp@cisco.com")
if mibBuilder.loadTexts:
    cSctpExtMIB.setDescription("An extension to the CISCO-IETF-SCTP-MIB.my used to provide additional information to manage the Stream Control Transmission Protocol (RFC 2960).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CSctpExtNotifications_ObjectIdentity = ObjectIdentity
cSctpExtNotifications = _CSctpExtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 0)
)
_CSctpExtObjects_ObjectIdentity = ObjectIdentity
cSctpExtObjects = _CSctpExtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1)
)
_CSctpScalarsExt_ObjectIdentity = ObjectIdentity
cSctpScalarsExt = _CSctpScalarsExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1)
)
_CSctpStatRtxChucks_Type = Counter32
_CSctpStatRtxChucks_Object = MibScalar
cSctpStatRtxChucks = _CSctpStatRtxChucks_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1, 1),
    _CSctpStatRtxChucks_Type()
)
cSctpStatRtxChucks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatRtxChucks.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatRtxChucks.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpStatRtxChucks.setReference("[sctp] section 6.3.3. Handle T3-rtx Expiration")
if mibBuilder.loadTexts:
    cSctpStatRtxChucks.setDescription("Number of SCTP chunks retransmitted due to the T3 timers expiring before the packet is acknowledged. ")
_CSctpStatRtxChucksFast_Type = Counter32
_CSctpStatRtxChucksFast_Object = MibScalar
cSctpStatRtxChucksFast = _CSctpStatRtxChucksFast_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1, 2),
    _CSctpStatRtxChucksFast_Type()
)
cSctpStatRtxChucksFast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatRtxChucksFast.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatRtxChucksFast.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpStatRtxChucksFast.setReference("[sctp] section 7.2.4.- Fast Retransmit on Gap Reports.")
if mibBuilder.loadTexts:
    cSctpStatRtxChucksFast.setDescription("Number of SCTP chunks retransmitted using the fast-recovery retransmission mechanism specified in [sctp].")
_CSctpStatDestAddressFailures_Type = Counter32
_CSctpStatDestAddressFailures_Object = MibScalar
cSctpStatDestAddressFailures = _CSctpStatDestAddressFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1, 3),
    _CSctpStatDestAddressFailures_Type()
)
cSctpStatDestAddressFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpStatDestAddressFailures.setStatus("current")
if mibBuilder.loadTexts:
    cSctpStatDestAddressFailures.setDescription("The accumulated number of times a destination IP address was marked unavailable since the start of this association. The IP destination address will be marked unavailable when the specified number of retransmissions have failed.")


class _CSctpCtrlPurgeTimeout_Type(Unsigned32):
    """Custom type cSctpCtrlPurgeTimeout based on Unsigned32"""
    defaultValue = 86400

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3600, 3000000),
    )


_CSctpCtrlPurgeTimeout_Type.__name__ = "Unsigned32"
_CSctpCtrlPurgeTimeout_Object = MibScalar
cSctpCtrlPurgeTimeout = _CSctpCtrlPurgeTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1, 4),
    _CSctpCtrlPurgeTimeout_Type()
)
cSctpCtrlPurgeTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSctpCtrlPurgeTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cSctpCtrlPurgeTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cSctpCtrlPurgeTimeout.setDescription("The amount of time the SCTP protocol software will wait before purging an associations TCB. An association TCB will exist until a management station sets the cSctpAssocState to deleteTCB or is purge by the protocol implementation. The protocol implementation will purge an association TCB using a combination of cSctpCtrlPurgeTimeout and cSctpCtrlMaxHeld. The cSctpCtrlPurgeTimeout ranges from the minimum of one hour to roughly one month. The default value is roughly one day.")


class _CSctpCtrlMaxHeld_Type(Unsigned32):
    """Custom type cSctpCtrlMaxHeld based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 10000),
    )


_CSctpCtrlMaxHeld_Type.__name__ = "Unsigned32"
_CSctpCtrlMaxHeld_Object = MibScalar
cSctpCtrlMaxHeld = _CSctpCtrlMaxHeld_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1, 5),
    _CSctpCtrlMaxHeld_Type()
)
cSctpCtrlMaxHeld.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSctpCtrlMaxHeld.setStatus("current")
if mibBuilder.loadTexts:
    cSctpCtrlMaxHeld.setUnits("association TCBs")
if mibBuilder.loadTexts:
    cSctpCtrlMaxHeld.setDescription("The maximum number of association TCBS that will be held after they have been marked closed and are no longer providing service. This limit is used to prevent excessive waste of resources.")


class _CSctpAddressStateNotifEnabled_Type(TruthValue):
    """Custom type cSctpAddressStateNotifEnabled based on TruthValue"""
    defaultValue = 2


_CSctpAddressStateNotifEnabled_Type.__name__ = "TruthValue"
_CSctpAddressStateNotifEnabled_Object = MibScalar
cSctpAddressStateNotifEnabled = _CSctpAddressStateNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 1, 6),
    _CSctpAddressStateNotifEnabled_Type()
)
cSctpAddressStateNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSctpAddressStateNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAddressStateNotifEnabled.setDescription("This object controls the generation of cSctpExtDestAddressStateChange as follows: 'true' Indicates that an address state change notification is to be generated whenever a IP address used by one or more associations becomes available or unavailable. That is, the notification generation is enabled. 'false' Indicates that an address state change notification generation is disabled.")
_CSctpExtTables_ObjectIdentity = ObjectIdentity
cSctpExtTables = _CSctpExtTables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2)
)
_CSctpAssocExtTable_Object = MibTable
cSctpAssocExtTable = _CSctpAssocExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cSctpAssocExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtTable.setDescription("A table containing SCTP association-specific information.")
_CSctpAssocExtEntry_Object = MibTableRow
cSctpAssocExtEntry = _CSctpAssocExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cSctpAssocExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtEntry.setDescription("General common variables and statistics for the whole association.")
_CSctpAssocExtRtoMin_Type = Unsigned32
_CSctpAssocExtRtoMin_Object = MibTableColumn
cSctpAssocExtRtoMin = _CSctpAssocExtRtoMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 1),
    _CSctpAssocExtRtoMin_Type()
)
cSctpAssocExtRtoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMin.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMin.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMin.setReference("[SIGAS] Telephony Signaling Transport over SCTP Applicability Statement")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMin.setDescription("The minimum value permitted by a SCTP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. Minimum recommended value is 1000 milliseconds. Some telephony applications could require less than 1 second, see [SIGAS] for further information.")
_CSctpAssocExtRtoMax_Type = Unsigned32
_CSctpAssocExtRtoMax_Object = MibTableColumn
cSctpAssocExtRtoMax = _CSctpAssocExtRtoMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 2),
    _CSctpAssocExtRtoMax_Type()
)
cSctpAssocExtRtoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMax.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMax.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoMax.setDescription("The maximum value permitted by a SCTP implementation for the retransmission timeout, measured in milliseconds. More refined semantics for objects of this type depend upon the algorithm used to determine the retransmission timeout. Recommended value is 60000 milliseconds.")
_CSctpAssocExtRtoInitial_Type = Unsigned32
_CSctpAssocExtRtoInitial_Object = MibTableColumn
cSctpAssocExtRtoInitial = _CSctpAssocExtRtoInitial_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 3),
    _CSctpAssocExtRtoInitial_Type()
)
cSctpAssocExtRtoInitial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoInitial.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoInitial.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocExtRtoInitial.setDescription("Initial value for the Retransmission timer. Recommended value is 3000 milliseconds.")
_CSctpAssocExtValCookieLife_Type = Unsigned32
_CSctpAssocExtValCookieLife_Object = MibTableColumn
cSctpAssocExtValCookieLife = _CSctpAssocExtValCookieLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 4),
    _CSctpAssocExtValCookieLife_Type()
)
cSctpAssocExtValCookieLife.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtValCookieLife.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtValCookieLife.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocExtValCookieLife.setDescription("Valid cookie life in the 4-way start-up handshake procedure. Recommended value: 60000 milliseconds.")
_CSctpAssocExtMaxInitRetr_Type = Unsigned32
_CSctpAssocExtMaxInitRetr_Object = MibTableColumn
cSctpAssocExtMaxInitRetr = _CSctpAssocExtMaxInitRetr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 5),
    _CSctpAssocExtMaxInitRetr_Type()
)
cSctpAssocExtMaxInitRetr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtMaxInitRetr.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtMaxInitRetr.setDescription("The maximum number of retransmissions at the start-up phase (INIT and COOKIE ECHO chunks). Recommended value: 8 attempts.")


class _CSctpAssocExtMTU_Type(Unsigned32):
    """Custom type cSctpAssocExtMTU based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(37, 65535),
    )


_CSctpAssocExtMTU_Type.__name__ = "Unsigned32"
_CSctpAssocExtMTU_Object = MibTableColumn
cSctpAssocExtMTU = _CSctpAssocExtMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 6),
    _CSctpAssocExtMTU_Type()
)
cSctpAssocExtMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtMTU.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtMTU.setUnits("bytes")
if mibBuilder.loadTexts:
    cSctpAssocExtMTU.setDescription("The Maximum Transmission Size to be used by this association. The size will the smallest MTU size supported by any of the IP Addresses used by the association.")


class _CSctpAssocExtLocRecWnd_Type(Unsigned32):
    """Custom type cSctpAssocExtLocRecWnd based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CSctpAssocExtLocRecWnd_Type.__name__ = "Unsigned32"
_CSctpAssocExtLocRecWnd_Object = MibTableColumn
cSctpAssocExtLocRecWnd = _CSctpAssocExtLocRecWnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 7),
    _CSctpAssocExtLocRecWnd_Type()
)
cSctpAssocExtLocRecWnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWnd.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWnd.setUnits("bytes")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWnd.setDescription("The current local receive window size for this association.")


class _CSctpAssocExtLocRecWndLowMark_Type(Gauge32):
    """Custom type cSctpAssocExtLocRecWndLowMark based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CSctpAssocExtLocRecWndLowMark_Type.__name__ = "Gauge32"
_CSctpAssocExtLocRecWndLowMark_Object = MibTableColumn
cSctpAssocExtLocRecWndLowMark = _CSctpAssocExtLocRecWndLowMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 8),
    _CSctpAssocExtLocRecWndLowMark_Type()
)
cSctpAssocExtLocRecWndLowMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWndLowMark.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWndLowMark.setUnits("bytes")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWndLowMark.setDescription("Low water mark for Local Receive Window Size.")
_CSctpAssocExtLocRecWndZeroCnt_Type = Counter32
_CSctpAssocExtLocRecWndZeroCnt_Object = MibTableColumn
cSctpAssocExtLocRecWndZeroCnt = _CSctpAssocExtLocRecWndZeroCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 9),
    _CSctpAssocExtLocRecWndZeroCnt_Type()
)
cSctpAssocExtLocRecWndZeroCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWndZeroCnt.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtLocRecWndZeroCnt.setDescription("Number of times the Local Receive window reached zero bytes.")


class _CSctpAssocExtRemRecWnd_Type(Unsigned32):
    """Custom type cSctpAssocExtRemRecWnd based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CSctpAssocExtRemRecWnd_Type.__name__ = "Unsigned32"
_CSctpAssocExtRemRecWnd_Object = MibTableColumn
cSctpAssocExtRemRecWnd = _CSctpAssocExtRemRecWnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 10),
    _CSctpAssocExtRemRecWnd_Type()
)
cSctpAssocExtRemRecWnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWnd.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWnd.setUnits("bytes")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWnd.setDescription("The Remote Receive Window Size for this association.")


class _CSctpAssocExtRemRecWndLowMark_Type(Gauge32):
    """Custom type cSctpAssocExtRemRecWndLowMark based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CSctpAssocExtRemRecWndLowMark_Type.__name__ = "Gauge32"
_CSctpAssocExtRemRecWndLowMark_Object = MibTableColumn
cSctpAssocExtRemRecWndLowMark = _CSctpAssocExtRemRecWndLowMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 11),
    _CSctpAssocExtRemRecWndLowMark_Type()
)
cSctpAssocExtRemRecWndLowMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWndLowMark.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWndLowMark.setUnits("bytes")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWndLowMark.setDescription("Low water mark for Remote Receive Window Size.")
_CSctpAssocExtRemRecWndZeroCnt_Type = Counter32
_CSctpAssocExtRemRecWndZeroCnt_Object = MibTableColumn
cSctpAssocExtRemRecWndZeroCnt = _CSctpAssocExtRemRecWndZeroCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 12),
    _CSctpAssocExtRemRecWndZeroCnt_Type()
)
cSctpAssocExtRemRecWndZeroCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWndZeroCnt.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRemRecWndZeroCnt.setDescription("Number of times the Remote Receive window reached zero bytes.")


class _CSctpAssocExtUlpQueued_Type(Gauge32):
    """Custom type cSctpAssocExtUlpQueued based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CSctpAssocExtUlpQueued_Type.__name__ = "Gauge32"
_CSctpAssocExtUlpQueued_Object = MibTableColumn
cSctpAssocExtUlpQueued = _CSctpAssocExtUlpQueued_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 13),
    _CSctpAssocExtUlpQueued_Type()
)
cSctpAssocExtUlpQueued.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueued.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueued.setUnits("datagrams")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueued.setDescription("Current number of IP datagrams waiting to be sent.")


class _CSctpAssocExtUlpQueuedHW_Type(Gauge32):
    """Custom type cSctpAssocExtUlpQueuedHW based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CSctpAssocExtUlpQueuedHW_Type.__name__ = "Gauge32"
_CSctpAssocExtUlpQueuedHW_Object = MibTableColumn
cSctpAssocExtUlpQueuedHW = _CSctpAssocExtUlpQueuedHW_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 14),
    _CSctpAssocExtUlpQueuedHW_Type()
)
cSctpAssocExtUlpQueuedHW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueuedHW.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueuedHW.setUnits("datagrams")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueuedHW.setDescription("High water mark for data grams waiting to be sent. Resetting this object is achieved by setting this object to 0. Attempting to set this object to any other value will result in a wrongValue error.")
_CSctpAssocExtUlpQueuedRT_Type = TimeStamp
_CSctpAssocExtUlpQueuedRT_Object = MibTableColumn
cSctpAssocExtUlpQueuedRT = _CSctpAssocExtUlpQueuedRT_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 15),
    _CSctpAssocExtUlpQueuedRT_Type()
)
cSctpAssocExtUlpQueuedRT.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueuedRT.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtUlpQueuedRT.setDescription("The time when cSctpAssocUlpQueuedHW was set to 0.")
_CSctpAssocExtChunksRecControl_Type = Counter32
_CSctpAssocExtChunksRecControl_Object = MibTableColumn
cSctpAssocExtChunksRecControl = _CSctpAssocExtChunksRecControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 16),
    _CSctpAssocExtChunksRecControl_Type()
)
cSctpAssocExtChunksRecControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecControl.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecControl.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecControl.setDescription("Number of control Chucks received by this association.")
_CSctpAssocExtChunksRecOrdered_Type = Counter32
_CSctpAssocExtChunksRecOrdered_Object = MibTableColumn
cSctpAssocExtChunksRecOrdered = _CSctpAssocExtChunksRecOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 17),
    _CSctpAssocExtChunksRecOrdered_Type()
)
cSctpAssocExtChunksRecOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecOrdered.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecOrdered.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecOrdered.setDescription("Number of Chucks received by this association where order is required.")
_CSctpAssocExtChunksRecUnOrdered_Type = Counter32
_CSctpAssocExtChunksRecUnOrdered_Object = MibTableColumn
cSctpAssocExtChunksRecUnOrdered = _CSctpAssocExtChunksRecUnOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 18),
    _CSctpAssocExtChunksRecUnOrdered_Type()
)
cSctpAssocExtChunksRecUnOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecUnOrdered.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecUnOrdered.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksRecUnOrdered.setDescription("Number of Chucks received by this association where order is not required.")
_CSctpAssocExtChunksSentControl_Type = Counter32
_CSctpAssocExtChunksSentControl_Object = MibTableColumn
cSctpAssocExtChunksSentControl = _CSctpAssocExtChunksSentControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 19),
    _CSctpAssocExtChunksSentControl_Type()
)
cSctpAssocExtChunksSentControl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentControl.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentControl.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentControl.setDescription("Number of control Chucks sent by this association.")
_CSctpAssocExtChunksSentOrdered_Type = Counter32
_CSctpAssocExtChunksSentOrdered_Object = MibTableColumn
cSctpAssocExtChunksSentOrdered = _CSctpAssocExtChunksSentOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 20),
    _CSctpAssocExtChunksSentOrdered_Type()
)
cSctpAssocExtChunksSentOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentOrdered.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentOrdered.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentOrdered.setDescription("Number of Chucks sent by this association where order is required.")
_CSctpAssocExtChunksSentUnOrdered_Type = Counter32
_CSctpAssocExtChunksSentUnOrdered_Object = MibTableColumn
cSctpAssocExtChunksSentUnOrdered = _CSctpAssocExtChunksSentUnOrdered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 21),
    _CSctpAssocExtChunksSentUnOrdered_Type()
)
cSctpAssocExtChunksSentUnOrdered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentUnOrdered.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentUnOrdered.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtChunksSentUnOrdered.setDescription("Number of Chucks sent by this association where order is not required.")
_CSctpAssocExtDatagramsRec_Type = Counter32
_CSctpAssocExtDatagramsRec_Object = MibTableColumn
cSctpAssocExtDatagramsRec = _CSctpAssocExtDatagramsRec_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 22),
    _CSctpAssocExtDatagramsRec_Type()
)
cSctpAssocExtDatagramsRec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtDatagramsRec.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtDatagramsRec.setUnits("datagrams")
if mibBuilder.loadTexts:
    cSctpAssocExtDatagramsRec.setDescription("Number of IP datagrams received by this association.")
_CSctpAssocExtDatagramsSent_Type = Counter32
_CSctpAssocExtDatagramsSent_Object = MibTableColumn
cSctpAssocExtDatagramsSent = _CSctpAssocExtDatagramsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 23),
    _CSctpAssocExtDatagramsSent_Type()
)
cSctpAssocExtDatagramsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtDatagramsSent.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtDatagramsSent.setUnits("datagrams")
if mibBuilder.loadTexts:
    cSctpAssocExtDatagramsSent.setDescription("Number of IP datagrams sent by this association.")
_CSctpAssocExtEffectiveAddrType_Type = InetAddressType
_CSctpAssocExtEffectiveAddrType_Object = MibTableColumn
cSctpAssocExtEffectiveAddrType = _CSctpAssocExtEffectiveAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 24),
    _CSctpAssocExtEffectiveAddrType_Type()
)
cSctpAssocExtEffectiveAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtEffectiveAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtEffectiveAddrType.setDescription("Internet type of effective destination IP address. This is the type of IP address to which traffic is currently sent for this association.")
_CSctpAssocExtEffectiveAddress_Type = InetAddress
_CSctpAssocExtEffectiveAddress_Object = MibTableColumn
cSctpAssocExtEffectiveAddress = _CSctpAssocExtEffectiveAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 25),
    _CSctpAssocExtEffectiveAddress_Type()
)
cSctpAssocExtEffectiveAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtEffectiveAddress.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtEffectiveAddress.setReference("[sctp] RFC2960 section 8.1 Endpoint Failure Detection")
if mibBuilder.loadTexts:
    cSctpAssocExtEffectiveAddress.setDescription("Effective destination IP address. This is the IP address to which traffic is currently sent for this association. This value can be any of the IP addresses defined in the cSctpAssocRemAddressExtTable Table.")
_CSctpAssocExtRtxChunksFast_Type = Counter32
_CSctpAssocExtRtxChunksFast_Object = MibTableColumn
cSctpAssocExtRtxChunksFast = _CSctpAssocExtRtxChunksFast_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 26),
    _CSctpAssocExtRtxChunksFast_Type()
)
cSctpAssocExtRtxChunksFast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtRtxChunksFast.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtRtxChunksFast.setUnits("chunks")
if mibBuilder.loadTexts:
    cSctpAssocExtRtxChunksFast.setReference("RFC 2960 section 7.2.4. - Fast Retransmit on Gap Reports.")
if mibBuilder.loadTexts:
    cSctpAssocExtRtxChunksFast.setDescription("The accumulated number of SCTP chunks retransmitted using the fast-recovery retransmission mechanism specified in [sctp] since the start of this association.")
_CSctpAssocExtBundleFlag_Type = TruthValue
_CSctpAssocExtBundleFlag_Object = MibTableColumn
cSctpAssocExtBundleFlag = _CSctpAssocExtBundleFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 27),
    _CSctpAssocExtBundleFlag_Type()
)
cSctpAssocExtBundleFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtBundleFlag.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtBundleFlag.setDescription("This objects indicates if the SCTP protocol allows chunks to be bundled into a single datagram as follows: 'true(1)' Indicates that chunks will be bundled. 'false(2)' Indicates that chunks will not be bundled.")


class _CSctpAssocExtBundleTimeout_Type(Unsigned32):
    """Custom type cSctpAssocExtBundleTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60000),
    )


_CSctpAssocExtBundleTimeout_Type.__name__ = "Unsigned32"
_CSctpAssocExtBundleTimeout_Object = MibTableColumn
cSctpAssocExtBundleTimeout = _CSctpAssocExtBundleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 1, 1, 28),
    _CSctpAssocExtBundleTimeout_Type()
)
cSctpAssocExtBundleTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocExtBundleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocExtBundleTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocExtBundleTimeout.setDescription("The amount time to wait to allow data chunks to accumulate so that they can be transmitted in the same datagram. The arrival of the first data chunk will start a timer that will expire in the specified milliseconds. All later chunks will be delayed until the timer expires. When the timer expires the data chunks will be sent out in one or more datagrams.")
_CSctpAssocRemAddressExtTable_Object = MibTable
cSctpAssocRemAddressExtTable = _CSctpAssocRemAddressExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cSctpAssocRemAddressExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressExtTable.setDescription("Expanded table of cSctpAssocRemAddressExtTable based on the AssocId index.")
_CSctpAssocRemAddressExtEntry_Object = MibTableRow
cSctpAssocRemAddressExtEntry = _CSctpAssocRemAddressExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cSctpAssocRemAddressExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressExtEntry.setDescription("Additional information about destination IP addresses.")
_CSctpAssocRemAddressFailedCnt_Type = Counter32
_CSctpAssocRemAddressFailedCnt_Object = MibTableColumn
cSctpAssocRemAddressFailedCnt = _CSctpAssocRemAddressFailedCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 2, 1, 1),
    _CSctpAssocRemAddressFailedCnt_Type()
)
cSctpAssocRemAddressFailedCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressFailedCnt.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressFailedCnt.setDescription("Number of times the destination address was marked as failed.")


class _CSctpAssocRemAddressSRTT_Type(Unsigned32):
    """Custom type cSctpAssocRemAddressSRTT based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CSctpAssocRemAddressSRTT_Type.__name__ = "Unsigned32"
_CSctpAssocRemAddressSRTT_Object = MibTableColumn
cSctpAssocRemAddressSRTT = _CSctpAssocRemAddressSRTT_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 1, 2, 2, 1, 2),
    _CSctpAssocRemAddressSRTT_Type()
)
cSctpAssocRemAddressSRTT.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressSRTT.setStatus("current")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressSRTT.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressSRTT.setReference("[sctp] section 6.3.1 RTO Calculation")
if mibBuilder.loadTexts:
    cSctpAssocRemAddressSRTT.setDescription("The Smoothed Round Trip Time(SRTT) is obtained by averaging the measured Rount trip times(RTT) between the local and remote systems on an IP Network. A value of '0' is reported for SRTT prior to the first successful RTT calculation.")
_CSctpExtConformance_ObjectIdentity = ObjectIdentity
cSctpExtConformance = _CSctpExtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3)
)
_CSctpExtCompliances_ObjectIdentity = ObjectIdentity
cSctpExtCompliances = _CSctpExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 1)
)
_CSctpExtGroups_ObjectIdentity = ObjectIdentity
cSctpExtGroups = _CSctpExtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2)
)
cSctpAssocEntry.registerAugmentions(
    ("CISCO-IETF-SCTP-EXT-MIB",
     "cSctpAssocExtEntry")
)
cSctpAssocExtEntry.setIndexNames(*cSctpAssocEntry.getIndexNames())
cSctpAssocRemAddressEntry.registerAugmentions(
    ("CISCO-IETF-SCTP-EXT-MIB",
     "cSctpAssocRemAddressExtEntry")
)
cSctpAssocRemAddressExtEntry.setIndexNames(*cSctpAssocRemAddressEntry.getIndexNames())

# Managed Objects groups

cSctpExtStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 1)
)
cSctpExtStatGroup.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpStatRtxChucks"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpStatRtxChucksFast"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpStatDestAddressFailures"))
)
if mibBuilder.loadTexts:
    cSctpExtStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpExtStatGroup.setDescription("A collection of objects providing SCTP per system basis statistics for all associations.")

cSctpExtCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 2)
)
cSctpExtCtrlGroup.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpCtrlPurgeTimeout"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpCtrlMaxHeld"))
)
if mibBuilder.loadTexts:
    cSctpExtCtrlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSctpExtCtrlGroup.setDescription("A collection of objects providing SCTP per system basis control behavior for all associations.")

cSctpExtAssocCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 3)
)
cSctpExtAssocCtrlGroup.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRtoMin"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRtoMax"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRtoInitial"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtValCookieLife"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtMaxInitRetr"))
)
if mibBuilder.loadTexts:
    cSctpExtAssocCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpExtAssocCtrlGroup.setDescription("Objects used to control the behavior each association.")

cSctpExtAssocStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 4)
)
cSctpExtAssocStatGroup.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtMTU"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtLocRecWnd"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtLocRecWndLowMark"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtLocRecWndZeroCnt"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRemRecWnd"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRemRecWndLowMark"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRemRecWndZeroCnt"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtUlpQueued"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtUlpQueuedHW"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtUlpQueuedRT"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksRecControl"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksRecOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksRecUnOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksSentControl"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksSentOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksSentUnOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtDatagramsRec"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtDatagramsSent"))
)
if mibBuilder.loadTexts:
    cSctpExtAssocStatGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cSctpExtAssocStatGroup.setDescription("Objects used to collect information and statistics on each association.")

cSctpExtAssocRemAddrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 5)
)
cSctpExtAssocRemAddrGroup.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocRemAddressFailedCnt"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocRemAddressSRTT"))
)
if mibBuilder.loadTexts:
    cSctpExtAssocRemAddrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cSctpExtAssocRemAddrGroup.setDescription("Objects used to collect information and statistics on each destination IP address.")

cSctpExtCtrlGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 7)
)
cSctpExtCtrlGroupRev1.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpCtrlPurgeTimeout"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpCtrlMaxHeld"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAddressStateNotifEnabled"))
)
if mibBuilder.loadTexts:
    cSctpExtCtrlGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cSctpExtCtrlGroupRev1.setDescription("A collection of objects providing SCTP per system basis control behavior for all associations.")

cSctpExtAssocStatGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 8)
)
cSctpExtAssocStatGroupRev1.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtMTU"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtLocRecWnd"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtLocRecWndLowMark"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtLocRecWndZeroCnt"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRemRecWnd"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRemRecWndLowMark"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRemRecWndZeroCnt"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtUlpQueued"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtUlpQueuedHW"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtUlpQueuedRT"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksRecControl"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksRecOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksRecUnOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksSentControl"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksSentOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtChunksSentUnOrdered"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtDatagramsRec"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtDatagramsSent"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtEffectiveAddrType"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtEffectiveAddress"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtRtxChunksFast"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtBundleTimeout"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpAssocExtBundleFlag"))
)
if mibBuilder.loadTexts:
    cSctpExtAssocStatGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cSctpExtAssocStatGroupRev1.setDescription("Objects used to collect information and statistics on each association.")


# Notification objects

cSctpExtDestAddressStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 0, 1)
)
cSctpExtDestAddressStateChange.setObjects(
    ("CISCO-IETF-SCTP-MIB", "cSctpAssocRemAddressStatus")
)
if mibBuilder.loadTexts:
    cSctpExtDestAddressStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSctpExtDestAddressStateChange.setDescription("The notification is generated when the state transition of cSctpAssocRemAddressStatus has occurred.")


# Notifications groups

cSctpExtAssocNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 2, 6)
)
cSctpExtAssocNotificationsGroup.setObjects(
    ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtDestAddressStateChange")
)
if mibBuilder.loadTexts:
    cSctpExtAssocNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSctpExtAssocNotificationsGroup.setDescription("Object used to provide notifications of state changes on destination IP addresses.")


# Agent capabilities


# Module compliance

cSctpExtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 1, 1)
)
cSctpExtCompliance.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtStatGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtCtrlGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocCtrlGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocStatGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocRemAddrGroup"))
)
if mibBuilder.loadTexts:
    cSctpExtCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cSctpExtCompliance.setDescription("The compliance statement for CISCO-IETF-SCTP-EXT-MIB.my.")

cSctpExtComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 76, 3, 1, 2)
)
cSctpExtComplianceRev1.setObjects(
      *(("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtStatGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocCtrlGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocRemAddrGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocNotificationsGroup"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtCtrlGroupRev1"),
        ("CISCO-IETF-SCTP-EXT-MIB", "cSctpExtAssocStatGroupRev1"))
)
if mibBuilder.loadTexts:
    cSctpExtComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSctpExtComplianceRev1.setDescription("The compliance statement for CISCO-IETF-SCTP-EXT-MIB.my.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-SCTP-EXT-MIB",
    **{"cSctpExtMIB": cSctpExtMIB,
       "cSctpExtNotifications": cSctpExtNotifications,
       "cSctpExtDestAddressStateChange": cSctpExtDestAddressStateChange,
       "cSctpExtObjects": cSctpExtObjects,
       "cSctpScalarsExt": cSctpScalarsExt,
       "cSctpStatRtxChucks": cSctpStatRtxChucks,
       "cSctpStatRtxChucksFast": cSctpStatRtxChucksFast,
       "cSctpStatDestAddressFailures": cSctpStatDestAddressFailures,
       "cSctpCtrlPurgeTimeout": cSctpCtrlPurgeTimeout,
       "cSctpCtrlMaxHeld": cSctpCtrlMaxHeld,
       "cSctpAddressStateNotifEnabled": cSctpAddressStateNotifEnabled,
       "cSctpExtTables": cSctpExtTables,
       "cSctpAssocExtTable": cSctpAssocExtTable,
       "cSctpAssocExtEntry": cSctpAssocExtEntry,
       "cSctpAssocExtRtoMin": cSctpAssocExtRtoMin,
       "cSctpAssocExtRtoMax": cSctpAssocExtRtoMax,
       "cSctpAssocExtRtoInitial": cSctpAssocExtRtoInitial,
       "cSctpAssocExtValCookieLife": cSctpAssocExtValCookieLife,
       "cSctpAssocExtMaxInitRetr": cSctpAssocExtMaxInitRetr,
       "cSctpAssocExtMTU": cSctpAssocExtMTU,
       "cSctpAssocExtLocRecWnd": cSctpAssocExtLocRecWnd,
       "cSctpAssocExtLocRecWndLowMark": cSctpAssocExtLocRecWndLowMark,
       "cSctpAssocExtLocRecWndZeroCnt": cSctpAssocExtLocRecWndZeroCnt,
       "cSctpAssocExtRemRecWnd": cSctpAssocExtRemRecWnd,
       "cSctpAssocExtRemRecWndLowMark": cSctpAssocExtRemRecWndLowMark,
       "cSctpAssocExtRemRecWndZeroCnt": cSctpAssocExtRemRecWndZeroCnt,
       "cSctpAssocExtUlpQueued": cSctpAssocExtUlpQueued,
       "cSctpAssocExtUlpQueuedHW": cSctpAssocExtUlpQueuedHW,
       "cSctpAssocExtUlpQueuedRT": cSctpAssocExtUlpQueuedRT,
       "cSctpAssocExtChunksRecControl": cSctpAssocExtChunksRecControl,
       "cSctpAssocExtChunksRecOrdered": cSctpAssocExtChunksRecOrdered,
       "cSctpAssocExtChunksRecUnOrdered": cSctpAssocExtChunksRecUnOrdered,
       "cSctpAssocExtChunksSentControl": cSctpAssocExtChunksSentControl,
       "cSctpAssocExtChunksSentOrdered": cSctpAssocExtChunksSentOrdered,
       "cSctpAssocExtChunksSentUnOrdered": cSctpAssocExtChunksSentUnOrdered,
       "cSctpAssocExtDatagramsRec": cSctpAssocExtDatagramsRec,
       "cSctpAssocExtDatagramsSent": cSctpAssocExtDatagramsSent,
       "cSctpAssocExtEffectiveAddrType": cSctpAssocExtEffectiveAddrType,
       "cSctpAssocExtEffectiveAddress": cSctpAssocExtEffectiveAddress,
       "cSctpAssocExtRtxChunksFast": cSctpAssocExtRtxChunksFast,
       "cSctpAssocExtBundleFlag": cSctpAssocExtBundleFlag,
       "cSctpAssocExtBundleTimeout": cSctpAssocExtBundleTimeout,
       "cSctpAssocRemAddressExtTable": cSctpAssocRemAddressExtTable,
       "cSctpAssocRemAddressExtEntry": cSctpAssocRemAddressExtEntry,
       "cSctpAssocRemAddressFailedCnt": cSctpAssocRemAddressFailedCnt,
       "cSctpAssocRemAddressSRTT": cSctpAssocRemAddressSRTT,
       "cSctpExtConformance": cSctpExtConformance,
       "cSctpExtCompliances": cSctpExtCompliances,
       "cSctpExtCompliance": cSctpExtCompliance,
       "cSctpExtComplianceRev1": cSctpExtComplianceRev1,
       "cSctpExtGroups": cSctpExtGroups,
       "cSctpExtStatGroup": cSctpExtStatGroup,
       "cSctpExtCtrlGroup": cSctpExtCtrlGroup,
       "cSctpExtAssocCtrlGroup": cSctpExtAssocCtrlGroup,
       "cSctpExtAssocStatGroup": cSctpExtAssocStatGroup,
       "cSctpExtAssocRemAddrGroup": cSctpExtAssocRemAddrGroup,
       "cSctpExtAssocNotificationsGroup": cSctpExtAssocNotificationsGroup,
       "cSctpExtCtrlGroupRev1": cSctpExtCtrlGroupRev1,
       "cSctpExtAssocStatGroupRev1": cSctpExtAssocStatGroupRev1}
)
