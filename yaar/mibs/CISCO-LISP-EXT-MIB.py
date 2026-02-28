# SNMP MIB module (CISCO-LISP-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LISP-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:01 2026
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

(AddressFamilyNumbers,) = mibBuilder.importSymbols(
    "IANA-ADDRESS-FAMILY-NUMBERS-MIB",
    "AddressFamilyNumbers")

(InetPortNumber,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetPortNumber")

(LispAddressType,
 lispEidRegistrationSiteName,
 lispFeaturesEntry,
 lispFeaturesMapCacheLimit,
 lispGlobalStatsEntry,
 lispMappingDatabaseTimeStamp,
 lispUseMapResolverState,
 lispUseMapServerState,
 lispUseProxyEtrState) = mibBuilder.importSymbols(
    "LISP-MIB",
    "LispAddressType",
    "lispEidRegistrationSiteName",
    "lispFeaturesEntry",
    "lispFeaturesMapCacheLimit",
    "lispGlobalStatsEntry",
    "lispMappingDatabaseTimeStamp",
    "lispUseMapResolverState",
    "lispUseMapServerState",
    "lispUseProxyEtrState")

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

ciscoLispExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825)
)
if mibBuilder.loadTexts:
    ciscoLispExtMIB.setRevisions(
        ("2015-05-13 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLispExtMIB.setLastUpdated("201505130000Z")
if mibBuilder.loadTexts:
    ciscoLispExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLispExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: lisp-support@cisco.com")
if mibBuilder.loadTexts:
    ciscoLispExtMIB.setDescription("This MIB is an extension to the IETF LISP-MIB module defined in RFC 7052. It contains Cisco defined managed objects and traps to support monitoring devices that support the Locator/ID Separation Protocol (LISP).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLispExtNotifications_ObjectIdentity = ObjectIdentity
ciscoLispExtNotifications = _CiscoLispExtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0)
)
_CiscoLispExtObjects_ObjectIdentity = ObjectIdentity
ciscoLispExtObjects = _CiscoLispExtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1)
)
_ClispExtEidRegRlocMembershipTable_Object = MibTable
clispExtEidRegRlocMembershipTable = _ClispExtEidRegRlocMembershipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1)
)
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipTable.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipTable.setReference("LISP RLOC Membership Distribution http://tools.ietf.org/html/draft-kouvelas-lisp-rloc-membership")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipTable.setDescription("This table lists the RLOC address gleaned from the map-server registration database for the purpose of RLOC membership. Entry on this table can also be added from configuration.")
_ClispExtEidRegRlocMembershipEntry_Object = MibTableRow
clispExtEidRegRlocMembershipEntry = _ClispExtEidRegRlocMembershipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1)
)
clispExtEidRegRlocMembershipEntry.setIndexNames(
    (0, "CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipInstanceID"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipEidAfi"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipRlocLength"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipRloc"),
)
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipEntry.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipEntry.setDescription("An entry describes an RLOC address gleaned from the map-server registration database.")


class _ClispExtEidRegRlocMembershipInstanceID_Type(Unsigned32):
    """Custom type clispExtEidRegRlocMembershipInstanceID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_ClispExtEidRegRlocMembershipInstanceID_Type.__name__ = "Unsigned32"
_ClispExtEidRegRlocMembershipInstanceID_Object = MibTableColumn
clispExtEidRegRlocMembershipInstanceID = _ClispExtEidRegRlocMembershipInstanceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 1),
    _ClispExtEidRegRlocMembershipInstanceID_Type()
)
clispExtEidRegRlocMembershipInstanceID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipInstanceID.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipInstanceID.setDescription("This object indicates the instance ID of the RLOC address.")
_ClispExtEidRegRlocMembershipEidAfi_Type = AddressFamilyNumbers
_ClispExtEidRegRlocMembershipEidAfi_Object = MibTableColumn
clispExtEidRegRlocMembershipEidAfi = _ClispExtEidRegRlocMembershipEidAfi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 2),
    _ClispExtEidRegRlocMembershipEidAfi_Type()
)
clispExtEidRegRlocMembershipEidAfi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipEidAfi.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipEidAfi.setDescription("This object indicates the IANA Address Family Identifier of the RLOC address.")


class _ClispExtEidRegRlocMembershipRlocLength_Type(Integer32):
    """Custom type clispExtEidRegRlocMembershipRlocLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_ClispExtEidRegRlocMembershipRlocLength_Type.__name__ = "Integer32"
_ClispExtEidRegRlocMembershipRlocLength_Object = MibTableColumn
clispExtEidRegRlocMembershipRlocLength = _ClispExtEidRegRlocMembershipRlocLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 3),
    _ClispExtEidRegRlocMembershipRlocLength_Type()
)
clispExtEidRegRlocMembershipRlocLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipRlocLength.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipRlocLength.setDescription("This object indicates the length of the RLOC address.")
_ClispExtEidRegRlocMembershipRloc_Type = LispAddressType
_ClispExtEidRegRlocMembershipRloc_Object = MibTableColumn
clispExtEidRegRlocMembershipRloc = _ClispExtEidRegRlocMembershipRloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 4),
    _ClispExtEidRegRlocMembershipRloc_Type()
)
clispExtEidRegRlocMembershipRloc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipRloc.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipRloc.setDescription("This object indicates the value of the RLOC address.")


class _ClispExtEidRegRlocMembershipMemberSince_Type(TimeStamp):
    """Custom type clispExtEidRegRlocMembershipMemberSince based on TimeStamp"""
    defaultValue = 0


_ClispExtEidRegRlocMembershipMemberSince_Type.__name__ = "TimeStamp"
_ClispExtEidRegRlocMembershipMemberSince_Object = MibTableColumn
clispExtEidRegRlocMembershipMemberSince = _ClispExtEidRegRlocMembershipMemberSince_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 5),
    _ClispExtEidRegRlocMembershipMemberSince_Type()
)
clispExtEidRegRlocMembershipMemberSince.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipMemberSince.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipMemberSince.setDescription("This object indicates the sysUpTime when this RLOC address was registered. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_ClispExtEidRegRlocMembershipGleaned_Type = TruthValue
_ClispExtEidRegRlocMembershipGleaned_Object = MibTableColumn
clispExtEidRegRlocMembershipGleaned = _ClispExtEidRegRlocMembershipGleaned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 6),
    _ClispExtEidRegRlocMembershipGleaned_Type()
)
clispExtEidRegRlocMembershipGleaned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipGleaned.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipGleaned.setDescription("This object indicates whether the RLOC address was gleaned from a received EID prefix registration. If this object is true, then it means the RLOC address was gleaned.")
_ClispExtEidRegRlocMembershipConfigured_Type = TruthValue
_ClispExtEidRegRlocMembershipConfigured_Object = MibTableColumn
clispExtEidRegRlocMembershipConfigured = _ClispExtEidRegRlocMembershipConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 1, 1, 7),
    _ClispExtEidRegRlocMembershipConfigured_Type()
)
clispExtEidRegRlocMembershipConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipConfigured.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipConfigured.setDescription("This object indicates whether the RLOC address was added by configuration. If this object is true, then it means the RLOC address was configured.")
_ClispExtRlocMembershipTable_Object = MibTable
clispExtRlocMembershipTable = _ClispExtRlocMembershipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2)
)
if mibBuilder.loadTexts:
    clispExtRlocMembershipTable.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipTable.setReference("LISP RLOC Membership Distribution http://tools.ietf.org/html/draft-kouvelas-lisp-rloc-membership")
if mibBuilder.loadTexts:
    clispExtRlocMembershipTable.setDescription("This table lists the RLOC membership learned by the xTR. Entry can be learned from the map-server or from configuration.")
_ClispExtRlocMembershipEntry_Object = MibTableRow
clispExtRlocMembershipEntry = _ClispExtRlocMembershipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1)
)
clispExtRlocMembershipEntry.setIndexNames(
    (0, "CISCO-LISP-EXT-MIB", "clispExtRlocMembershipInstanceID"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtRlocMembershipEidAfi"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtRlocMembershipRlocLength"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtRlocMembershipRloc"),
)
if mibBuilder.loadTexts:
    clispExtRlocMembershipEntry.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipEntry.setDescription("An entry describes the RLOC membership learned by the xTR.")


class _ClispExtRlocMembershipInstanceID_Type(Unsigned32):
    """Custom type clispExtRlocMembershipInstanceID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_ClispExtRlocMembershipInstanceID_Type.__name__ = "Unsigned32"
_ClispExtRlocMembershipInstanceID_Object = MibTableColumn
clispExtRlocMembershipInstanceID = _ClispExtRlocMembershipInstanceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 1),
    _ClispExtRlocMembershipInstanceID_Type()
)
clispExtRlocMembershipInstanceID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtRlocMembershipInstanceID.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipInstanceID.setDescription("This object indicates the instance ID of the RLOC membership.")
_ClispExtRlocMembershipEidAfi_Type = AddressFamilyNumbers
_ClispExtRlocMembershipEidAfi_Object = MibTableColumn
clispExtRlocMembershipEidAfi = _ClispExtRlocMembershipEidAfi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 2),
    _ClispExtRlocMembershipEidAfi_Type()
)
clispExtRlocMembershipEidAfi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtRlocMembershipEidAfi.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipEidAfi.setDescription("This object indicates the IANA Address Family Identifier of the RLOC membership.")


class _ClispExtRlocMembershipRlocLength_Type(Integer32):
    """Custom type clispExtRlocMembershipRlocLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_ClispExtRlocMembershipRlocLength_Type.__name__ = "Integer32"
_ClispExtRlocMembershipRlocLength_Object = MibTableColumn
clispExtRlocMembershipRlocLength = _ClispExtRlocMembershipRlocLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 3),
    _ClispExtRlocMembershipRlocLength_Type()
)
clispExtRlocMembershipRlocLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtRlocMembershipRlocLength.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipRlocLength.setDescription("This object indicates the length of the RLOC membership.")
_ClispExtRlocMembershipRloc_Type = LispAddressType
_ClispExtRlocMembershipRloc_Object = MibTableColumn
clispExtRlocMembershipRloc = _ClispExtRlocMembershipRloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 4),
    _ClispExtRlocMembershipRloc_Type()
)
clispExtRlocMembershipRloc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtRlocMembershipRloc.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipRloc.setDescription("This object indicates the value of the RLOC membership.")


class _ClispExtRlocMembershipMemberSince_Type(TimeStamp):
    """Custom type clispExtRlocMembershipMemberSince based on TimeStamp"""
    defaultValue = 0


_ClispExtRlocMembershipMemberSince_Type.__name__ = "TimeStamp"
_ClispExtRlocMembershipMemberSince_Object = MibTableColumn
clispExtRlocMembershipMemberSince = _ClispExtRlocMembershipMemberSince_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 5),
    _ClispExtRlocMembershipMemberSince_Type()
)
clispExtRlocMembershipMemberSince.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtRlocMembershipMemberSince.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipMemberSince.setDescription("This object indicates the sysUpTime when the RLOC membership was added. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_ClispExtRlocMembershipDiscovered_Type = TruthValue
_ClispExtRlocMembershipDiscovered_Object = MibTableColumn
clispExtRlocMembershipDiscovered = _ClispExtRlocMembershipDiscovered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 6),
    _ClispExtRlocMembershipDiscovered_Type()
)
clispExtRlocMembershipDiscovered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtRlocMembershipDiscovered.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipDiscovered.setDescription("This object indicates whether the RLOC membership was learned from the map-server. If this object is true, then it means the RLOC membership was learned.")
_ClispExtRlocMembershipConfigured_Type = TruthValue
_ClispExtRlocMembershipConfigured_Object = MibTableColumn
clispExtRlocMembershipConfigured = _ClispExtRlocMembershipConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 2, 1, 7),
    _ClispExtRlocMembershipConfigured_Type()
)
clispExtRlocMembershipConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtRlocMembershipConfigured.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipConfigured.setDescription("This object indicates whether the RLOC membership was added by configuration. If this object is true, then it means the RLOC membership was configured.")
_ClispExtReliableTransportSessionTable_Object = MibTable
clispExtReliableTransportSessionTable = _ClispExtReliableTransportSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3)
)
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionTable.setReference("LISP Reliable Transport http://tools.ietf.org/html/draft-kouvelas-lisp-reliable-transport")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionTable.setDescription("This table lists the reliable transport sessions. The session may or may not be in established state.")
_ClispExtReliableTransportSessionEntry_Object = MibTableRow
clispExtReliableTransportSessionEntry = _ClispExtReliableTransportSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1)
)
clispExtReliableTransportSessionEntry.setIndexNames(
    (0, "CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionPeerAddressLength"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionPeerAddress"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionPeerPort"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionLocalAddressLength"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionLocalAddress"),
    (0, "CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionLocalPort"),
)
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionEntry.setDescription("An entry describes the reliable transport session.")


class _ClispExtReliableTransportSessionPeerAddressLength_Type(Integer32):
    """Custom type clispExtReliableTransportSessionPeerAddressLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_ClispExtReliableTransportSessionPeerAddressLength_Type.__name__ = "Integer32"
_ClispExtReliableTransportSessionPeerAddressLength_Object = MibTableColumn
clispExtReliableTransportSessionPeerAddressLength = _ClispExtReliableTransportSessionPeerAddressLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 1),
    _ClispExtReliableTransportSessionPeerAddressLength_Type()
)
clispExtReliableTransportSessionPeerAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionPeerAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionPeerAddressLength.setDescription("This object indicates the length of the reliable transport session peer address.")
_ClispExtReliableTransportSessionPeerAddress_Type = LispAddressType
_ClispExtReliableTransportSessionPeerAddress_Object = MibTableColumn
clispExtReliableTransportSessionPeerAddress = _ClispExtReliableTransportSessionPeerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 2),
    _ClispExtReliableTransportSessionPeerAddress_Type()
)
clispExtReliableTransportSessionPeerAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionPeerAddress.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionPeerAddress.setDescription("This object indicates the peer address of the reliable transport session.")
_ClispExtReliableTransportSessionPeerPort_Type = InetPortNumber
_ClispExtReliableTransportSessionPeerPort_Object = MibTableColumn
clispExtReliableTransportSessionPeerPort = _ClispExtReliableTransportSessionPeerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 3),
    _ClispExtReliableTransportSessionPeerPort_Type()
)
clispExtReliableTransportSessionPeerPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionPeerPort.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionPeerPort.setDescription("This object indicates the peer port of the reliable transport session.")


class _ClispExtReliableTransportSessionLocalAddressLength_Type(Integer32):
    """Custom type clispExtReliableTransportSessionLocalAddressLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_ClispExtReliableTransportSessionLocalAddressLength_Type.__name__ = "Integer32"
_ClispExtReliableTransportSessionLocalAddressLength_Object = MibTableColumn
clispExtReliableTransportSessionLocalAddressLength = _ClispExtReliableTransportSessionLocalAddressLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 4),
    _ClispExtReliableTransportSessionLocalAddressLength_Type()
)
clispExtReliableTransportSessionLocalAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLocalAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLocalAddressLength.setDescription("This object indicates the length of the reliable transport session local address.")
_ClispExtReliableTransportSessionLocalAddress_Type = LispAddressType
_ClispExtReliableTransportSessionLocalAddress_Object = MibTableColumn
clispExtReliableTransportSessionLocalAddress = _ClispExtReliableTransportSessionLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 5),
    _ClispExtReliableTransportSessionLocalAddress_Type()
)
clispExtReliableTransportSessionLocalAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLocalAddress.setDescription("This object indicates the local address of the reliable transport session.")
_ClispExtReliableTransportSessionLocalPort_Type = InetPortNumber
_ClispExtReliableTransportSessionLocalPort_Object = MibTableColumn
clispExtReliableTransportSessionLocalPort = _ClispExtReliableTransportSessionLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 6),
    _ClispExtReliableTransportSessionLocalPort_Type()
)
clispExtReliableTransportSessionLocalPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLocalPort.setDescription("This object indicates the local port of the reliable transport session.")


class _ClispExtReliableTransportSessionState_Type(Integer32):
    """Custom type clispExtReliableTransportSessionState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_ClispExtReliableTransportSessionState_Type.__name__ = "Integer32"
_ClispExtReliableTransportSessionState_Object = MibTableColumn
clispExtReliableTransportSessionState = _ClispExtReliableTransportSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 7),
    _ClispExtReliableTransportSessionState_Type()
)
clispExtReliableTransportSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionState.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionState.setDescription("This object indicates the state of the reliable transport session.")


class _ClispExtReliableTransportSessionLastStateChangeTime_Type(TimeStamp):
    """Custom type clispExtReliableTransportSessionLastStateChangeTime based on TimeStamp"""
    defaultValue = 0


_ClispExtReliableTransportSessionLastStateChangeTime_Type.__name__ = "TimeStamp"
_ClispExtReliableTransportSessionLastStateChangeTime_Object = MibTableColumn
clispExtReliableTransportSessionLastStateChangeTime = _ClispExtReliableTransportSessionLastStateChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 8),
    _ClispExtReliableTransportSessionLastStateChangeTime_Type()
)
clispExtReliableTransportSessionLastStateChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLastStateChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionLastStateChangeTime.setDescription("This object indicates the sysUpTime of the last UP/DOWN state transition on the reliable transport session.")


class _ClispExtReliableTransportSessionEstablishmentRole_Type(Integer32):
    """Custom type clispExtReliableTransportSessionEstablishmentRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("passive", 1),
          ("active", 2))
    )


_ClispExtReliableTransportSessionEstablishmentRole_Type.__name__ = "Integer32"
_ClispExtReliableTransportSessionEstablishmentRole_Object = MibTableColumn
clispExtReliableTransportSessionEstablishmentRole = _ClispExtReliableTransportSessionEstablishmentRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 9),
    _ClispExtReliableTransportSessionEstablishmentRole_Type()
)
clispExtReliableTransportSessionEstablishmentRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionEstablishmentRole.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionEstablishmentRole.setDescription("This object indicates the role of the reliable transport session. 'active' Connection was initiated locally by the LISP router. 'passive' Connection was accepted by the LISP router listening on the well-known local transport port.")
_ClispExtReliableTransportSessionMessagesIn_Type = Counter64
_ClispExtReliableTransportSessionMessagesIn_Object = MibTableColumn
clispExtReliableTransportSessionMessagesIn = _ClispExtReliableTransportSessionMessagesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 10),
    _ClispExtReliableTransportSessionMessagesIn_Type()
)
clispExtReliableTransportSessionMessagesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionMessagesIn.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionMessagesIn.setDescription("This object indicates the number of messages received on this reliable transport session.")
_ClispExtReliableTransportSessionMessagesOut_Type = Counter64
_ClispExtReliableTransportSessionMessagesOut_Object = MibTableColumn
clispExtReliableTransportSessionMessagesOut = _ClispExtReliableTransportSessionMessagesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 11),
    _ClispExtReliableTransportSessionMessagesOut_Type()
)
clispExtReliableTransportSessionMessagesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionMessagesOut.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionMessagesOut.setDescription("This object indicates the number of messages sent on this reliable transport session.")
_ClispExtReliableTransportSessionBytesIn_Type = Counter64
_ClispExtReliableTransportSessionBytesIn_Object = MibTableColumn
clispExtReliableTransportSessionBytesIn = _ClispExtReliableTransportSessionBytesIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 12),
    _ClispExtReliableTransportSessionBytesIn_Type()
)
clispExtReliableTransportSessionBytesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionBytesIn.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionBytesIn.setDescription("This object indicates the number of bytes received on this reliable transport session.")
_ClispExtReliableTransportSessionBytesOut_Type = Counter64
_ClispExtReliableTransportSessionBytesOut_Object = MibTableColumn
clispExtReliableTransportSessionBytesOut = _ClispExtReliableTransportSessionBytesOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 3, 1, 13),
    _ClispExtReliableTransportSessionBytesOut_Type()
)
clispExtReliableTransportSessionBytesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionBytesOut.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionBytesOut.setDescription("This object indicates the number of bytes sent on this reliable transport session.")
_ClispExtGlobalStatsTable_Object = MibTable
clispExtGlobalStatsTable = _ClispExtGlobalStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 4)
)
if mibBuilder.loadTexts:
    clispExtGlobalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    clispExtGlobalStatsTable.setDescription("This table lists statistic to augment the lispGlobalStatsTable.")
_ClispExtGlobalStatsEntry_Object = MibTableRow
clispExtGlobalStatsEntry = _ClispExtGlobalStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 4, 1)
)
if mibBuilder.loadTexts:
    clispExtGlobalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    clispExtGlobalStatsEntry.setDescription("An entry containing additional global statistics information.")
_ClispExtGlobalStatsEidRegMoreSpecificEntryCount_Type = Unsigned32
_ClispExtGlobalStatsEidRegMoreSpecificEntryCount_Object = MibTableColumn
clispExtGlobalStatsEidRegMoreSpecificEntryCount = _ClispExtGlobalStatsEidRegMoreSpecificEntryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 4, 1, 1),
    _ClispExtGlobalStatsEidRegMoreSpecificEntryCount_Type()
)
clispExtGlobalStatsEidRegMoreSpecificEntryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtGlobalStatsEidRegMoreSpecificEntryCount.setStatus("current")
if mibBuilder.loadTexts:
    clispExtGlobalStatsEidRegMoreSpecificEntryCount.setDescription("This object indicates the number of EID prefix registration that are accepted as a result of the accept-more-specific configuration.")
_ClispExtFeaturesTable_Object = MibTable
clispExtFeaturesTable = _ClispExtFeaturesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 5)
)
if mibBuilder.loadTexts:
    clispExtFeaturesTable.setStatus("current")
if mibBuilder.loadTexts:
    clispExtFeaturesTable.setDescription("This table contains additional LISP feature entries for lispFeaturesTable.")
_ClispExtFeaturesEntry_Object = MibTableRow
clispExtFeaturesEntry = _ClispExtFeaturesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 5, 1)
)
if mibBuilder.loadTexts:
    clispExtFeaturesEntry.setStatus("current")
if mibBuilder.loadTexts:
    clispExtFeaturesEntry.setDescription("An entry containing additional LISP feature information.")
_ClispExtFeaturesEidRegMoreSpecificWarningThreshold_Type = Unsigned32
_ClispExtFeaturesEidRegMoreSpecificWarningThreshold_Object = MibTableColumn
clispExtFeaturesEidRegMoreSpecificWarningThreshold = _ClispExtFeaturesEidRegMoreSpecificWarningThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 5, 1, 1),
    _ClispExtFeaturesEidRegMoreSpecificWarningThreshold_Type()
)
clispExtFeaturesEidRegMoreSpecificWarningThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificWarningThreshold.setStatus("current")
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificWarningThreshold.setDescription("This object indicates the warning threshold for the accept-more-specific registration count on the map-server.")
_ClispExtFeaturesEidRegMoreSpecificLimit_Type = Unsigned32
_ClispExtFeaturesEidRegMoreSpecificLimit_Object = MibTableColumn
clispExtFeaturesEidRegMoreSpecificLimit = _ClispExtFeaturesEidRegMoreSpecificLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 5, 1, 2),
    _ClispExtFeaturesEidRegMoreSpecificLimit_Type()
)
clispExtFeaturesEidRegMoreSpecificLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificLimit.setStatus("current")
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificLimit.setDescription("This object indicates the accept-more-specific registration limit on the map-server.")
_ClispExtFeaturesMapCacheWarningThreshold_Type = Unsigned32
_ClispExtFeaturesMapCacheWarningThreshold_Object = MibTableColumn
clispExtFeaturesMapCacheWarningThreshold = _ClispExtFeaturesMapCacheWarningThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 5, 1, 3),
    _ClispExtFeaturesMapCacheWarningThreshold_Type()
)
clispExtFeaturesMapCacheWarningThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtFeaturesMapCacheWarningThreshold.setStatus("current")
if mibBuilder.loadTexts:
    clispExtFeaturesMapCacheWarningThreshold.setDescription("This object indicates the map-cache warning threshold on the xTR.")
_ClispExtNotificationObjects_ObjectIdentity = ObjectIdentity
clispExtNotificationObjects = _ClispExtNotificationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 6)
)


class _ClispExtEidRegFailureCause_Type(Integer32):
    """Custom type clispExtEidRegFailureCause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noEidPrefixConfiguration", 1),
          ("authenticationFailure", 2),
          ("allowedLocatorMismatch", 3))
    )


_ClispExtEidRegFailureCause_Type.__name__ = "Integer32"
_ClispExtEidRegFailureCause_Object = MibScalar
clispExtEidRegFailureCause = _ClispExtEidRegFailureCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 6, 1),
    _ClispExtEidRegFailureCause_Type()
)
clispExtEidRegFailureCause.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    clispExtEidRegFailureCause.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegFailureCause.setDescription("This object indicates the cause of the map registration failure on the map-server. 'noEidPrefixConfiguration' No site configuration to accept registration for EID prefix. 'authenticationFailure' Failed to authenticate map-register for EID prefix. 'allowedLocatorMismatch' map-register contains RLOC that is not in the site's allowed locator list.")


class _ClispExtEidRegMapRequestDroppedCause_Type(Integer32):
    """Custom type clispExtEidRegMapRequestDroppedCause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("malformedRequest", 1),
          ("noMatchingEidRegistration", 2),
          ("allowedLocatorPolicyViolation", 3))
    )


_ClispExtEidRegMapRequestDroppedCause_Type.__name__ = "Integer32"
_ClispExtEidRegMapRequestDroppedCause_Object = MibScalar
clispExtEidRegMapRequestDroppedCause = _ClispExtEidRegMapRequestDroppedCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 6, 2),
    _ClispExtEidRegMapRequestDroppedCause_Type()
)
clispExtEidRegMapRequestDroppedCause.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    clispExtEidRegMapRequestDroppedCause.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegMapRequestDroppedCause.setDescription("This object indicates the cause of the map-request drop on the map-resolver. 'malformedRequest' map-request is not valid. 'noMatchingEidRegistration' could not find matching EID registration for the map-request. 'allowedLocatorPolicyViolation' map request does not conform to the configured allowed-locator policy.")
_ClispExtGlobalObjects_ObjectIdentity = ObjectIdentity
clispExtGlobalObjects = _ClispExtGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 7)
)
_ClispExtEidRegMoreSpecificWarningThreshold_Type = Unsigned32
_ClispExtEidRegMoreSpecificWarningThreshold_Object = MibScalar
clispExtEidRegMoreSpecificWarningThreshold = _ClispExtEidRegMoreSpecificWarningThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 7, 1),
    _ClispExtEidRegMoreSpecificWarningThreshold_Type()
)
clispExtEidRegMoreSpecificWarningThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificWarningThreshold.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificWarningThreshold.setDescription("This object indicates the warning threshold for the accept-more-specific registration count on the map-server. This warning threshold is applicable to all EID instances.")
_ClispExtEidRegMoreSpecificLimit_Type = Unsigned32
_ClispExtEidRegMoreSpecificLimit_Object = MibScalar
clispExtEidRegMoreSpecificLimit = _ClispExtEidRegMoreSpecificLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 7, 2),
    _ClispExtEidRegMoreSpecificLimit_Type()
)
clispExtEidRegMoreSpecificLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificLimit.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificLimit.setDescription("This object indicates the accept-more-specific registration limit on the map-server. This is applicable to all EID instances.")
_ClispExtEidRegMoreSpecificCount_Type = Unsigned32
_ClispExtEidRegMoreSpecificCount_Object = MibScalar
clispExtEidRegMoreSpecificCount = _ClispExtEidRegMoreSpecificCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 1, 7, 3),
    _ClispExtEidRegMoreSpecificCount_Type()
)
clispExtEidRegMoreSpecificCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificCount.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificCount.setDescription("This object indicates the number of map registrations accepted as a result of accept-more-specific configuration. This is applicable to all EID instances.")
_CiscoLispExtConformance_ObjectIdentity = ObjectIdentity
ciscoLispExtConformance = _CiscoLispExtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2)
)
_CiscoLispExtCompliances_ObjectIdentity = ObjectIdentity
ciscoLispExtCompliances = _CiscoLispExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 1)
)
_CiscoLispExtGroups_ObjectIdentity = ObjectIdentity
ciscoLispExtGroups = _CiscoLispExtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2)
)
lispGlobalStatsEntry.registerAugmentions(
    ("CISCO-LISP-EXT-MIB",
     "clispExtGlobalStatsEntry")
)
clispExtGlobalStatsEntry.setIndexNames(*lispGlobalStatsEntry.getIndexNames())
lispFeaturesEntry.registerAugmentions(
    ("CISCO-LISP-EXT-MIB",
     "clispExtFeaturesEntry")
)
clispExtFeaturesEntry.setIndexNames(*lispFeaturesEntry.getIndexNames())

# Managed Objects groups

clispExtEidRegRlocMembershipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 2)
)
clispExtEidRegRlocMembershipGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipMemberSince"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipGleaned"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipConfigured"))
)
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegRlocMembershipGroup.setDescription("A collection of objects to support reporting MapServer database of RLOC membership.")

clispExtRlocMembershipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 3)
)
clispExtRlocMembershipGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtRlocMembershipMemberSince"),
        ("CISCO-LISP-EXT-MIB", "clispExtRlocMembershipDiscovered"),
        ("CISCO-LISP-EXT-MIB", "clispExtRlocMembershipConfigured"))
)
if mibBuilder.loadTexts:
    clispExtRlocMembershipGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtRlocMembershipGroup.setDescription("A collection of objects to support reporting RLOC membership information.")

clispExtReliableTransportSessionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 4)
)
clispExtReliableTransportSessionGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionState"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionLastStateChangeTime"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionEstablishmentRole"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionMessagesIn"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionMessagesOut"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionBytesIn"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionBytesOut"))
)
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtReliableTransportSessionGroup.setDescription("A collection of objects to support reporting \\ ReliableTransportSession information.")

clispExtGlobalStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 5)
)
clispExtGlobalStatsGroup.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtGlobalStatsEidRegMoreSpecificEntryCount")
)
if mibBuilder.loadTexts:
    clispExtGlobalStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtGlobalStatsGroup.setDescription("A collection of objects to support reporting \\ Cisco define augments to the lispGlobalStatsTable")

clispExtFeaturesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 6)
)
clispExtFeaturesGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtFeaturesEidRegMoreSpecificWarningThreshold"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesEidRegMoreSpecificLimit"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesMapCacheWarningThreshold"))
)
if mibBuilder.loadTexts:
    clispExtFeaturesGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtFeaturesGroup.setDescription("A collection of objects to support reporting \\ Cisco define augments to the lispFeaturesTable.")

clispExtNotificationSupportGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 7)
)
clispExtNotificationSupportGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtEidRegFailureCause"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMapRequestDroppedCause"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificWarningThreshold"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificLimit"))
)
if mibBuilder.loadTexts:
    clispExtNotificationSupportGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtNotificationSupportGroup.setDescription("A collection of objects to be supplied within notifications.")

clispExtEidRegMoreSpecificValuesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 8)
)
clispExtEidRegMoreSpecificValuesGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificWarningThreshold"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificLimit"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificCount"))
)
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificValuesGroup.setStatus("current")
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificValuesGroup.setDescription("A collection of objects to be supplied within notifications.")


# Notification objects

clispExtUseMapResolverStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 1)
)
clispExtUseMapResolverStateChange.setObjects(
    ("LISP-MIB", "lispUseMapResolverState")
)
if mibBuilder.loadTexts:
    clispExtUseMapResolverStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtUseMapResolverStateChange.setDescription("The device generates this notification when the map-resolver reachability state changes. The lispUseMapResolverAddressLength and lispUseMapResolverAddress values are attached to the notification object ID.")

clispExtReliableTransportStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 2)
)
clispExtReliableTransportStateChange.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionState")
)
if mibBuilder.loadTexts:
    clispExtReliableTransportStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtReliableTransportStateChange.setDescription("The device generates this notification when the reliable transport session state changes. The clispReliableTransportSessionPeerAddressLength, clispReliableTransportSessionPeerAddress, clispReliableTransportSessionPeerPort, clispReliableTransportSessionLocalAddressLength, clispReliableTransportSessionLocalAddress, clispReliableTransportSessionLocalPort values are attached to the notification object ID.")

clispExtMappingDatabaseEidRegFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 3)
)
clispExtMappingDatabaseEidRegFailure.setObjects(
      *(("LISP-MIB", "lispMappingDatabaseTimeStamp"),
        ("LISP-MIB", "lispUseMapServerState"))
)
if mibBuilder.loadTexts:
    clispExtMappingDatabaseEidRegFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtMappingDatabaseEidRegFailure.setDescription("The device generates this notification when the xTR fails to register a database mapping with the map-server. The lispMappingDatabaseEidLength, lispMappingDatabaseEid, lispUseMapServerAddressLength, lispUseMapServerAddress values are attached to the notification object ID.")

clispExtUseMapServerStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 4)
)
clispExtUseMapServerStateChange.setObjects(
    ("LISP-MIB", "lispUseMapServerState")
)
if mibBuilder.loadTexts:
    clispExtUseMapServerStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtUseMapServerStateChange.setDescription("The device generates this notification when the map-server reachability state changes. The lispUseMapServerAddressLength and lispUseMapServerAddress values are attached to the notification object ID.")

clispExtUseProxyEtrStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 5)
)
clispExtUseProxyEtrStateChange.setObjects(
    ("LISP-MIB", "lispUseProxyEtrState")
)
if mibBuilder.loadTexts:
    clispExtUseProxyEtrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtUseProxyEtrStateChange.setDescription("The device generates this notification when the proxy ETR reachability state changes. The lispUseProxyEtrAddressLength and lispUseProxyEtrAddress values are attached to the notification object ID.")

clispExtEidRegSiteAllRegistrationsExpired = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 6)
)
clispExtEidRegSiteAllRegistrationsExpired.setObjects(
    ("LISP-MIB", "lispEidRegistrationSiteName")
)
if mibBuilder.loadTexts:
    clispExtEidRegSiteAllRegistrationsExpired.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtEidRegSiteAllRegistrationsExpired.setDescription("The device generates this notification when all the registration for a site expires on the map-server. The lispEidRegistrationEidLength and lispEidRegistrationEid values are attached to the notification object ID.")

clispExtEidRegFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 7)
)
clispExtEidRegFailure.setObjects(
      *(("LISP-MIB", "lispEidRegistrationSiteName"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegFailureCause"))
)
if mibBuilder.loadTexts:
    clispExtEidRegFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtEidRegFailure.setDescription("The device generates this notification when the map-server fails to accept a map registration. The lispEidRegistrationEidLength and lispEidRegistrationEid values are attached to the notification object ID. If clispExtEidRegFailureCause value is noEidPrefixConfiguration(1) the lispEidRegistrationSiteName object in the notification will be empty.")

clispExtFeaturesEidRegMoreSpecificLimitReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 8)
)
clispExtFeaturesEidRegMoreSpecificLimitReached.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtFeaturesEidRegMoreSpecificLimit")
)
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificLimitReached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificLimitReached.setDescription("The device generates this notification when the map-server has reached the limit of the number of map registrations it can accept as a result of the accept-more-specific configuration. This notification is instance specific. The lispFeaturesInstanceID and lispFeaturesAddressFamily values are attached to the notification object ID.")

clispExtFeaturesEidRegMoreSpecificWarningThresholdReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 9)
)
clispExtFeaturesEidRegMoreSpecificWarningThresholdReached.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtFeaturesEidRegMoreSpecificWarningThreshold")
)
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificWarningThresholdReached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtFeaturesEidRegMoreSpecificWarningThresholdReached.setDescription("The device generates this notification when the map-server has reached the threshold of the number of map registrations it can accept as a result of accept-more-specific configuration. This notification is instance specific. The lispFeaturesInstanceID and lispFeaturesAddressFamily values are attached to the notification object ID.")

clispExtEidRegMapRequestDropped = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 10)
)
clispExtEidRegMapRequestDropped.setObjects(
      *(("LISP-MIB", "lispEidRegistrationSiteName"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMapRequestDroppedCause"))
)
if mibBuilder.loadTexts:
    clispExtEidRegMapRequestDropped.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtEidRegMapRequestDropped.setDescription("The device generates this notification when the map-resolver drops a map-request because the map-request does not conform to configured policy. The lispEidRegistrationEidLength and lispEidRegistrationEid values are attached to the notification object ID.")

clispExtEidRegMoreSpecificLimitReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 11)
)
clispExtEidRegMoreSpecificLimitReached.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificLimit")
)
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificLimitReached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificLimitReached.setDescription("The device generates this notification when the map-server has reached the limit of the number of map registrations it can accept as a result of the accept-more-specific configuration. This notification is router LISP instance specific.")

clispExtEidRegMoreSpecificWarningThresholdReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 12)
)
clispExtEidRegMoreSpecificWarningThresholdReached.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificWarningThreshold")
)
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificWarningThresholdReached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtEidRegMoreSpecificWarningThresholdReached.setDescription("The device generates this notification when the map-server has reached the threshold of the number of map registrations it can accept as a result of accept-more-specific configuration. This notification is router LISP instance specific.")

clispExtFeaturesMapCacheLimitReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 13)
)
clispExtFeaturesMapCacheLimitReached.setObjects(
    ("LISP-MIB", "lispFeaturesMapCacheLimit")
)
if mibBuilder.loadTexts:
    clispExtFeaturesMapCacheLimitReached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtFeaturesMapCacheLimitReached.setDescription("The device generates this notification when the xTR has reached the limit of the number of map-cache it can create. This notification is instance specific. The lispFeaturesInstanceID and lispFeaturesAddressFamily values are attached to the notification object ID.")

clispExtFeaturesMapCacheWarningThresholdReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 0, 14)
)
clispExtFeaturesMapCacheWarningThresholdReached.setObjects(
    ("CISCO-LISP-EXT-MIB", "clispExtFeaturesMapCacheWarningThreshold")
)
if mibBuilder.loadTexts:
    clispExtFeaturesMapCacheWarningThresholdReached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtFeaturesMapCacheWarningThresholdReached.setDescription("The device generates this notification when the xTR has reached the threshold of the number of map-cache it can create. This notification is instance specific. The lispFeaturesInstanceID and lispFeaturesAddressFamily values are attached to the notification object ID.")


# Notifications groups

clispExtNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 2, 1)
)
clispExtNotificationsGroup.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtUseMapResolverStateChange"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportStateChange"),
        ("CISCO-LISP-EXT-MIB", "clispExtMappingDatabaseEidRegFailure"),
        ("CISCO-LISP-EXT-MIB", "clispExtUseMapServerStateChange"),
        ("CISCO-LISP-EXT-MIB", "clispExtUseProxyEtrStateChange"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegSiteAllRegistrationsExpired"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegFailure"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificLimitReached"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificWarningThresholdReached"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMapRequestDropped"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesEidRegMoreSpecificLimitReached"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesEidRegMoreSpecificWarningThresholdReached"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesMapCacheLimitReached"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesMapCacheWarningThresholdReached"))
)
if mibBuilder.loadTexts:
    clispExtNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clispExtNotificationsGroup.setDescription("Objects required for LISP notifications.")


# Agent capabilities


# Module compliance

ciscoLispExtMIBComplianceAll = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 1, 1)
)
ciscoLispExtMIBComplianceAll.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtRlocMembershipGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtNotificationsGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtGlobalStatsGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtNotificationSupportGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificValuesGroup"))
)
if mibBuilder.loadTexts:
    ciscoLispExtMIBComplianceAll.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLispExtMIBComplianceAll.setDescription("Compliance requirement for implementations of CISCO-LISP-EXT-MIB by all LISP (P)xTR devices. Map-server database of gleaned RLOC addresses only need to be supported on LISP Map Server.")

ciscoLispExtMIBComplianceMapServer = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 825, 2, 1, 2)
)
ciscoLispExtMIBComplianceMapServer.setObjects(
      *(("CISCO-LISP-EXT-MIB", "clispExtEidRegRlocMembershipGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtReliableTransportSessionGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtNotificationsGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtGlobalStatsGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtFeaturesGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtNotificationSupportGroup"),
        ("CISCO-LISP-EXT-MIB", "clispExtEidRegMoreSpecificValuesGroup"))
)
if mibBuilder.loadTexts:
    ciscoLispExtMIBComplianceMapServer.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLispExtMIBComplianceMapServer.setDescription("Compliance requirement for implementations of CISCO-LISP-EXT-MIB by LISP Map Server devices.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LISP-EXT-MIB",
    **{"ciscoLispExtMIB": ciscoLispExtMIB,
       "ciscoLispExtNotifications": ciscoLispExtNotifications,
       "clispExtUseMapResolverStateChange": clispExtUseMapResolverStateChange,
       "clispExtReliableTransportStateChange": clispExtReliableTransportStateChange,
       "clispExtMappingDatabaseEidRegFailure": clispExtMappingDatabaseEidRegFailure,
       "clispExtUseMapServerStateChange": clispExtUseMapServerStateChange,
       "clispExtUseProxyEtrStateChange": clispExtUseProxyEtrStateChange,
       "clispExtEidRegSiteAllRegistrationsExpired": clispExtEidRegSiteAllRegistrationsExpired,
       "clispExtEidRegFailure": clispExtEidRegFailure,
       "clispExtFeaturesEidRegMoreSpecificLimitReached": clispExtFeaturesEidRegMoreSpecificLimitReached,
       "clispExtFeaturesEidRegMoreSpecificWarningThresholdReached": clispExtFeaturesEidRegMoreSpecificWarningThresholdReached,
       "clispExtEidRegMapRequestDropped": clispExtEidRegMapRequestDropped,
       "clispExtEidRegMoreSpecificLimitReached": clispExtEidRegMoreSpecificLimitReached,
       "clispExtEidRegMoreSpecificWarningThresholdReached": clispExtEidRegMoreSpecificWarningThresholdReached,
       "clispExtFeaturesMapCacheLimitReached": clispExtFeaturesMapCacheLimitReached,
       "clispExtFeaturesMapCacheWarningThresholdReached": clispExtFeaturesMapCacheWarningThresholdReached,
       "ciscoLispExtObjects": ciscoLispExtObjects,
       "clispExtEidRegRlocMembershipTable": clispExtEidRegRlocMembershipTable,
       "clispExtEidRegRlocMembershipEntry": clispExtEidRegRlocMembershipEntry,
       "clispExtEidRegRlocMembershipInstanceID": clispExtEidRegRlocMembershipInstanceID,
       "clispExtEidRegRlocMembershipEidAfi": clispExtEidRegRlocMembershipEidAfi,
       "clispExtEidRegRlocMembershipRlocLength": clispExtEidRegRlocMembershipRlocLength,
       "clispExtEidRegRlocMembershipRloc": clispExtEidRegRlocMembershipRloc,
       "clispExtEidRegRlocMembershipMemberSince": clispExtEidRegRlocMembershipMemberSince,
       "clispExtEidRegRlocMembershipGleaned": clispExtEidRegRlocMembershipGleaned,
       "clispExtEidRegRlocMembershipConfigured": clispExtEidRegRlocMembershipConfigured,
       "clispExtRlocMembershipTable": clispExtRlocMembershipTable,
       "clispExtRlocMembershipEntry": clispExtRlocMembershipEntry,
       "clispExtRlocMembershipInstanceID": clispExtRlocMembershipInstanceID,
       "clispExtRlocMembershipEidAfi": clispExtRlocMembershipEidAfi,
       "clispExtRlocMembershipRlocLength": clispExtRlocMembershipRlocLength,
       "clispExtRlocMembershipRloc": clispExtRlocMembershipRloc,
       "clispExtRlocMembershipMemberSince": clispExtRlocMembershipMemberSince,
       "clispExtRlocMembershipDiscovered": clispExtRlocMembershipDiscovered,
       "clispExtRlocMembershipConfigured": clispExtRlocMembershipConfigured,
       "clispExtReliableTransportSessionTable": clispExtReliableTransportSessionTable,
       "clispExtReliableTransportSessionEntry": clispExtReliableTransportSessionEntry,
       "clispExtReliableTransportSessionPeerAddressLength": clispExtReliableTransportSessionPeerAddressLength,
       "clispExtReliableTransportSessionPeerAddress": clispExtReliableTransportSessionPeerAddress,
       "clispExtReliableTransportSessionPeerPort": clispExtReliableTransportSessionPeerPort,
       "clispExtReliableTransportSessionLocalAddressLength": clispExtReliableTransportSessionLocalAddressLength,
       "clispExtReliableTransportSessionLocalAddress": clispExtReliableTransportSessionLocalAddress,
       "clispExtReliableTransportSessionLocalPort": clispExtReliableTransportSessionLocalPort,
       "clispExtReliableTransportSessionState": clispExtReliableTransportSessionState,
       "clispExtReliableTransportSessionLastStateChangeTime": clispExtReliableTransportSessionLastStateChangeTime,
       "clispExtReliableTransportSessionEstablishmentRole": clispExtReliableTransportSessionEstablishmentRole,
       "clispExtReliableTransportSessionMessagesIn": clispExtReliableTransportSessionMessagesIn,
       "clispExtReliableTransportSessionMessagesOut": clispExtReliableTransportSessionMessagesOut,
       "clispExtReliableTransportSessionBytesIn": clispExtReliableTransportSessionBytesIn,
       "clispExtReliableTransportSessionBytesOut": clispExtReliableTransportSessionBytesOut,
       "clispExtGlobalStatsTable": clispExtGlobalStatsTable,
       "clispExtGlobalStatsEntry": clispExtGlobalStatsEntry,
       "clispExtGlobalStatsEidRegMoreSpecificEntryCount": clispExtGlobalStatsEidRegMoreSpecificEntryCount,
       "clispExtFeaturesTable": clispExtFeaturesTable,
       "clispExtFeaturesEntry": clispExtFeaturesEntry,
       "clispExtFeaturesEidRegMoreSpecificWarningThreshold": clispExtFeaturesEidRegMoreSpecificWarningThreshold,
       "clispExtFeaturesEidRegMoreSpecificLimit": clispExtFeaturesEidRegMoreSpecificLimit,
       "clispExtFeaturesMapCacheWarningThreshold": clispExtFeaturesMapCacheWarningThreshold,
       "clispExtNotificationObjects": clispExtNotificationObjects,
       "clispExtEidRegFailureCause": clispExtEidRegFailureCause,
       "clispExtEidRegMapRequestDroppedCause": clispExtEidRegMapRequestDroppedCause,
       "clispExtGlobalObjects": clispExtGlobalObjects,
       "clispExtEidRegMoreSpecificWarningThreshold": clispExtEidRegMoreSpecificWarningThreshold,
       "clispExtEidRegMoreSpecificLimit": clispExtEidRegMoreSpecificLimit,
       "clispExtEidRegMoreSpecificCount": clispExtEidRegMoreSpecificCount,
       "ciscoLispExtConformance": ciscoLispExtConformance,
       "ciscoLispExtCompliances": ciscoLispExtCompliances,
       "ciscoLispExtMIBComplianceAll": ciscoLispExtMIBComplianceAll,
       "ciscoLispExtMIBComplianceMapServer": ciscoLispExtMIBComplianceMapServer,
       "ciscoLispExtGroups": ciscoLispExtGroups,
       "clispExtNotificationsGroup": clispExtNotificationsGroup,
       "clispExtEidRegRlocMembershipGroup": clispExtEidRegRlocMembershipGroup,
       "clispExtRlocMembershipGroup": clispExtRlocMembershipGroup,
       "clispExtReliableTransportSessionGroup": clispExtReliableTransportSessionGroup,
       "clispExtGlobalStatsGroup": clispExtGlobalStatsGroup,
       "clispExtFeaturesGroup": clispExtFeaturesGroup,
       "clispExtNotificationSupportGroup": clispExtNotificationSupportGroup,
       "clispExtEidRegMoreSpecificValuesGroup": clispExtEidRegMoreSpecificValuesGroup}
)
