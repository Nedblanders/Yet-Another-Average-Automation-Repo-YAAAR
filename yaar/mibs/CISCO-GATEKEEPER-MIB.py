# SNMP MIB module (CISCO-GATEKEEPER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GATEKEEPER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:24 2026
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

(CgkGatekeeperID,
 CgkNAddress,
 CgkNAddressTag,
 CgkTAddressTag) = mibBuilder.importSymbols(
    "CISCO-H323-TC-MIB",
    "CgkGatekeeperID",
    "CgkNAddress",
    "CgkNAddressTag",
    "CgkTAddressTag")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoGatekeeperMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40)
)
if mibBuilder.loadTexts:
    ciscoGatekeeperMIB.setRevisions(
        ("2007-08-29 00:00",
         "2007-08-28 00:00",
         "2003-03-13 00:00",
         "2002-03-12 00:00",
         "2001-09-20 00:00",
         "2001-04-09 00:00",
         "2000-06-26 00:00",
         "2000-03-10 00:00",
         "1998-10-09 12:00")
    )
if mibBuilder.loadTexts:
    ciscoGatekeeperMIB.setLastUpdated("200708290000Z")
if mibBuilder.loadTexts:
    ciscoGatekeeperMIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    ciscoGatekeeperMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-h323@cisco.com")
if mibBuilder.loadTexts:
    ciscoGatekeeperMIB.setDescription("The MIB Module supports the functions of a gatekeeper. The gatekeeper is a function of the H.323 Packet Based Multimedia Communications Systems, a standard of TU. The gatekeeper provides address translation and controls access to the network for H.323 terminals.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGatekeeperMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGatekeeperMIBObjects = _CiscoGatekeeperMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1)
)
_CgkZone_ObjectIdentity = ObjectIdentity
cgkZone = _CgkZone_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1)
)
_CgkZoneTable_Object = MibTable
cgkZoneTable = _CgkZoneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cgkZoneTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneTable.setDescription("The table contains the local zones supported by the Gatekeeper and the remote zones which the Gatekeeper may or has interacted with.")
_CgkZoneEntry_Object = MibTableRow
cgkZoneEntry = _CgkZoneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1)
)
cgkZoneEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkZoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneEntry.setDescription("An entry (conceptual row) in the cgkZoneTable. An entry may be created administratively or by the gatekeeper during normal gatekeeper operations. No writable objects may be changed while cgkZoneRowStatus is 'active'. When removing an entry from the table, corresponding entries in the cgkZoneSubnetTable and cgkLocalZoneTable may be removed.")


class _CgkZoneIndex_Type(Unsigned32):
    """Custom type cgkZoneIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgkZoneIndex_Type.__name__ = "Unsigned32"
_CgkZoneIndex_Object = MibTableColumn
cgkZoneIndex = _CgkZoneIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 1),
    _CgkZoneIndex_Type()
)
cgkZoneIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgkZoneIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneIndex.setDescription("An unsigned integer value whose only significance is to uniquely identify the conceptual row. The value has no significance.")
_CgkZoneZoneName_Type = CgkGatekeeperID
_CgkZoneZoneName_Object = MibTableColumn
cgkZoneZoneName = _CgkZoneZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 2),
    _CgkZoneZoneName_Type()
)
cgkZoneZoneName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneZoneName.setDescription("The name of the zone . e.g. zone1.company.com This object is required for zone creation.")


class _CgkZoneDomain_Type(SnmpAdminString):
    """Custom type cgkZoneDomain based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CgkZoneDomain_Type.__name__ = "SnmpAdminString"
_CgkZoneDomain_Object = MibTableColumn
cgkZoneDomain = _CgkZoneDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 3),
    _CgkZoneDomain_Type()
)
cgkZoneDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneDomain.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneDomain.setDescription("The domain name. e.g. company.com This object is required for zone creation.")


class _CgkZoneRasAddressTag_Type(CgkTAddressTag):
    """Custom type cgkZoneRasAddressTag based on CgkTAddressTag"""
    defaultValue = 1


_CgkZoneRasAddressTag_Type.__name__ = "CgkTAddressTag"
_CgkZoneRasAddressTag_Object = MibTableColumn
cgkZoneRasAddressTag = _CgkZoneRasAddressTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 4),
    _CgkZoneRasAddressTag_Type()
)
cgkZoneRasAddressTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneRasAddressTag.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneRasAddressTag.setDescription("The tag identifying the underlying type of cgkZoneRasAddress.")


class _CgkZoneRasAddress_Type(TAddress):
    """Custom type cgkZoneRasAddress based on TAddress"""
    defaultHexValue = "00"


_CgkZoneRasAddress_Type.__name__ = "TAddress"
_CgkZoneRasAddress_Object = MibTableColumn
cgkZoneRasAddress = _CgkZoneRasAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 5),
    _CgkZoneRasAddress_Type()
)
cgkZoneRasAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneRasAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneRasAddress.setDescription("The RAS Signal transport address of the gatekeeper supporting the zone.")


class _CgkZoneIrrFrequency_Type(Integer32):
    """Custom type cgkZoneIrrFrequency based on Integer32"""
    defaultValue = 240

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgkZoneIrrFrequency_Type.__name__ = "Integer32"
_CgkZoneIrrFrequency_Object = MibTableColumn
cgkZoneIrrFrequency = _CgkZoneIrrFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 6),
    _CgkZoneIrrFrequency_Type()
)
cgkZoneIrrFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneIrrFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneIrrFrequency.setDescription("The IRR time a gatekeeper returns in an ACF.")


class _CgkZoneLocalZone_Type(TruthValue):
    """Custom type cgkZoneLocalZone based on TruthValue"""
    defaultValue = 1


_CgkZoneLocalZone_Type.__name__ = "TruthValue"
_CgkZoneLocalZone_Object = MibTableColumn
cgkZoneLocalZone = _CgkZoneLocalZone_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 7),
    _CgkZoneLocalZone_Type()
)
cgkZoneLocalZone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneLocalZone.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneLocalZone.setDescription("If this gatekeeper manages the zone, then this value is 'true' otherwise it is false.")


class _CgkZoneDefaultSubnetFlags_Type(Integer32):
    """Custom type cgkZoneDefaultSubnetFlags based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CgkZoneDefaultSubnetFlags_Type.__name__ = "Integer32"
_CgkZoneDefaultSubnetFlags_Object = MibTableColumn
cgkZoneDefaultSubnetFlags = _CgkZoneDefaultSubnetFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 8),
    _CgkZoneDefaultSubnetFlags_Type()
)
cgkZoneDefaultSubnetFlags.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneDefaultSubnetFlags.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneDefaultSubnetFlags.setDescription("If there is no entry in the cgkZoneSubnetTable matching the subnet of the GRQ originator, then the gatekeeper uses the value of this object for determining the response. The description of the value is: enable Gatekeeper response to a GRQ/LRQ is GCF/LCF if the GRQ/LRQ has a matching or NULL gatekeeperIdentifier. disable Gatekeeper does not respond if the gatekeeper identifier in the GRQ/LRQ doesn't match.")
_CgkZoneAddressLookupFailures_Type = Counter32
_CgkZoneAddressLookupFailures_Object = MibTableColumn
cgkZoneAddressLookupFailures = _CgkZoneAddressLookupFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 9),
    _CgkZoneAddressLookupFailures_Type()
)
cgkZoneAddressLookupFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkZoneAddressLookupFailures.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneAddressLookupFailures.setDescription("The number of times the gatekeeper is unable to resolve an address.")
_CgkZoneEndpointTimeouts_Type = Counter32
_CgkZoneEndpointTimeouts_Object = MibTableColumn
cgkZoneEndpointTimeouts = _CgkZoneEndpointTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 10),
    _CgkZoneEndpointTimeouts_Type()
)
cgkZoneEndpointTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkZoneEndpointTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneEndpointTimeouts.setDescription("The number of times the cgkEpTimeToLive has expired for an endpoint in this zone.")
_CgkZoneOtherFailures_Type = Counter32
_CgkZoneOtherFailures_Object = MibTableColumn
cgkZoneOtherFailures = _CgkZoneOtherFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 11),
    _CgkZoneOtherFailures_Type()
)
cgkZoneOtherFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkZoneOtherFailures.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneOtherFailures.setDescription("The number of call attempts which have failed for reasons other than cgkZoneEndpointTimeouts or cgkZoneAddressLookupFailures.")
_CgkZoneLRQs_Type = Counter32
_CgkZoneLRQs_Object = MibTableColumn
cgkZoneLRQs = _CgkZoneLRQs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 12),
    _CgkZoneLRQs_Type()
)
cgkZoneLRQs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkZoneLRQs.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneLRQs.setDescription("The number of LRQs received by the gatekeeper for a particular local zone. If cgkZoneLocalZone is 'false' then the value of this object has no meaning.")
_CgkZoneRowStatus_Type = RowStatus
_CgkZoneRowStatus_Object = MibTableColumn
cgkZoneRowStatus = _CgkZoneRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 1, 1, 13),
    _CgkZoneRowStatus_Type()
)
cgkZoneRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneRowStatus.setDescription("The row status of the entry. This object is required to create or delete rows administratively. The transition from 'active' to 'notInService' may not be supported. No objects in the row may be modified when the row is 'active'.")
_CgkZoneSubnetTable_Object = MibTable
cgkZoneSubnetTable = _CgkZoneSubnetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cgkZoneSubnetTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetTable.setDescription("The table identifies communication characteristics between a gatekeeper and endpoints whose RAS address is on specified IP subnets. This table is appropriate for a zone whose znRasAddressTag is 'ipv4' or 'ipv6'.")
_CgkZoneSubnetEntry_Object = MibTableRow
cgkZoneSubnetEntry = _CgkZoneSubnetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2, 1)
)
cgkZoneSubnetEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneSubnetTag"),
    (1, "CISCO-GATEKEEPER-MIB", "cgkZoneSubnetAddress"),
)
if mibBuilder.loadTexts:
    cgkZoneSubnetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetEntry.setDescription("An entry in the cgkZoneSubnetTable is a configured item giving gatekeeper protocol behavior with endpoints whose RAS address is in the specified subnet. An entry may be created only administratively. Writable objects may be changed while a conceptual row is 'active'.")
_CgkZoneSubnetTag_Type = CgkNAddressTag
_CgkZoneSubnetTag_Object = MibTableColumn
cgkZoneSubnetTag = _CgkZoneSubnetTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2, 1, 1),
    _CgkZoneSubnetTag_Type()
)
cgkZoneSubnetTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgkZoneSubnetTag.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetTag.setDescription("The tag identifying the underlying type of cgkZoneSubnetAddress and cgkZoneSubnetMask.")
_CgkZoneSubnetAddress_Type = CgkNAddress
_CgkZoneSubnetAddress_Object = MibTableColumn
cgkZoneSubnetAddress = _CgkZoneSubnetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2, 1, 2),
    _CgkZoneSubnetAddress_Type()
)
cgkZoneSubnetAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgkZoneSubnetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetAddress.setDescription("The subnet address of the zone.")
_CgkZoneSubnetMask_Type = CgkNAddress
_CgkZoneSubnetMask_Object = MibTableColumn
cgkZoneSubnetMask = _CgkZoneSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2, 1, 3),
    _CgkZoneSubnetMask_Type()
)
cgkZoneSubnetMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetMask.setDescription("The subnet mask and cgkZoneSubnetAddress must have the relationship (cgkZoneSubnetAddress & cgkZoneSubnetMask) == cgkZoneSubnetAddress that is the bitwise AND of cgkZoneSubnetAddress with cgkZoneSubnetAddress must equal cgkZoneSubnetAddress otherwise the set request shall fail with a 'inconsistentValue' error. This object is required for row creation.")


class _CgkZoneSubnetFlags_Type(Integer32):
    """Custom type cgkZoneSubnetFlags based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CgkZoneSubnetFlags_Type.__name__ = "Integer32"
_CgkZoneSubnetFlags_Object = MibTableColumn
cgkZoneSubnetFlags = _CgkZoneSubnetFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2, 1, 4),
    _CgkZoneSubnetFlags_Type()
)
cgkZoneSubnetFlags.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneSubnetFlags.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetFlags.setDescription("If there is an entry in the cgkZoneSubnetTable matching the subnet of the GRQ/LRQ originator, then the gatekeeper uses the value of this attribute to determine the response. The description of the value follows: enable Gatekeeper response to a GRQ/LRQ is GCF/LCF if the GRQ/LRQ has a matching or NULL gatekeeperIdentifier. disable Gatekeeper does not respond if the gatekeeper identifier in the GRQ/LRQ doesn't match.")
_CgkZoneSubnetRowStatus_Type = RowStatus
_CgkZoneSubnetRowStatus_Object = MibTableColumn
cgkZoneSubnetRowStatus = _CgkZoneSubnetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 2, 1, 5),
    _CgkZoneSubnetRowStatus_Type()
)
cgkZoneSubnetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgkZoneSubnetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetRowStatus.setDescription("The row status of the entry. New rows are created using 'createAndGo' and deleted using 'destroy'. Once 'active' this object may be set to only 'destroy' and only cgkZoneSubnetFlags may be modified.")
_CgkLocalZoneTable_Object = MibTable
cgkLocalZoneTable = _CgkLocalZoneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cgkLocalZoneTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneTable.setDescription("The table contains information specific to the local zones supported by the Gatekeeper.")
_CgkLocalZoneEntry_Object = MibTableRow
cgkLocalZoneEntry = _CgkLocalZoneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1)
)
cgkLocalZoneEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkLocalZoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneEntry.setDescription("A single gatekeeper locally managed zone. An entry is created in this table when an entry in the cgkZoneTable is created with cgkZoneLocalZone set to a value of true. The entry is removed when its associated entry in the cgkZoneTable is deleted or when cgkZoneLocalZone is set false.")
_CgkLZoneACFs_Type = Counter32
_CgkLZoneACFs_Object = MibTableColumn
cgkLZoneACFs = _CgkLZoneACFs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 1),
    _CgkLZoneACFs_Type()
)
cgkLZoneACFs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneACFs.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneACFs.setDescription("The number of ACFs sent by the gatekeeper for the local zone.")
_CgkLZoneARJs_Type = Counter32
_CgkLZoneARJs_Object = MibTableColumn
cgkLZoneARJs = _CgkLZoneARJs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 2),
    _CgkLZoneARJs_Type()
)
cgkLZoneARJs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneARJs.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneARJs.setDescription("The number of ARJs sent by the gatekeeper for the local zone.")


class _CgkLZoneTotalBandwidth_Type(Integer32):
    """Custom type cgkLZoneTotalBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1000000000),
    )


_CgkLZoneTotalBandwidth_Type.__name__ = "Integer32"
_CgkLZoneTotalBandwidth_Object = MibTableColumn
cgkLZoneTotalBandwidth = _CgkLZoneTotalBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 3),
    _CgkLZoneTotalBandwidth_Type()
)
cgkLZoneTotalBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkLZoneTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneTotalBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkLZoneTotalBandwidth.setDescription("The maximum bidirectional bandwidth which a gatekeeper can allocate to all calls in the zone. Value must be greater than or equal to the value specified in cgkLZoneInterZoneBandwith. A value of -1 indicates no bandwidth limitation has been set, and the value defined by cgkMIBDefaultTotalBandwidth is used.")


class _CgkLZoneAllocTotalBandwidth_Type(Gauge32):
    """Custom type cgkLZoneAllocTotalBandwidth based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_CgkLZoneAllocTotalBandwidth_Type.__name__ = "Gauge32"
_CgkLZoneAllocTotalBandwidth_Object = MibTableColumn
cgkLZoneAllocTotalBandwidth = _CgkLZoneAllocTotalBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 4),
    _CgkLZoneAllocTotalBandwidth_Type()
)
cgkLZoneAllocTotalBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneAllocTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneAllocTotalBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkLZoneAllocTotalBandwidth.setDescription("The total bidirectional bandwidth allocated by the gatekeeper to the active calls. This value will not exceed the value of cgkLZoneTotalBandwidth.")


class _CgkLZoneInterzoneBandwidth_Type(Integer32):
    """Custom type cgkLZoneInterzoneBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1000000000),
    )


_CgkLZoneInterzoneBandwidth_Type.__name__ = "Integer32"
_CgkLZoneInterzoneBandwidth_Object = MibTableColumn
cgkLZoneInterzoneBandwidth = _CgkLZoneInterzoneBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 5),
    _CgkLZoneInterzoneBandwidth_Type()
)
cgkLZoneInterzoneBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkLZoneInterzoneBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneInterzoneBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkLZoneInterzoneBandwidth.setDescription("The maximum bidirectional bandwidth which a gatekeeper can allocate to all calls between this zone and all other zones. Value must be less than or equal to the value specified in cgkLZoneTotalBandwith. A value of -1 indicates no bandwidth limitation has been set, and the value defined by cgkMIBDefaultInterzoneBandwidth is used.")


class _CgkLZoneAllocInterzoneBandwidth_Type(Gauge32):
    """Custom type cgkLZoneAllocInterzoneBandwidth based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_CgkLZoneAllocInterzoneBandwidth_Type.__name__ = "Gauge32"
_CgkLZoneAllocInterzoneBandwidth_Object = MibTableColumn
cgkLZoneAllocInterzoneBandwidth = _CgkLZoneAllocInterzoneBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 6),
    _CgkLZoneAllocInterzoneBandwidth_Type()
)
cgkLZoneAllocInterzoneBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneAllocInterzoneBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneAllocInterzoneBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkLZoneAllocInterzoneBandwidth.setDescription("The total bidirectional bandwidth allocated by the gatekeeper to the active calls between this zone and all other zones. This value will not exceed the value of cgkLZoneInterzoneBandwidth.")


class _CgkLZoneSessionBandwidth_Type(Integer32):
    """Custom type cgkLZoneSessionBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 50000),
    )


_CgkLZoneSessionBandwidth_Type.__name__ = "Integer32"
_CgkLZoneSessionBandwidth_Object = MibTableColumn
cgkLZoneSessionBandwidth = _CgkLZoneSessionBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 7),
    _CgkLZoneSessionBandwidth_Type()
)
cgkLZoneSessionBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkLZoneSessionBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneSessionBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkLZoneSessionBandwidth.setDescription("The maximum bidirectional bandwidth which a gatekeeper can allocate to a call in this zone. A value of -1 indicates no bandwidth limitation has been set, and the value defined by cgkMIBDefaultSessionBandwidth is used.")


class _CgkLZoneProxiedCall_Type(Integer32):
    """Custom type cgkLZoneProxiedCall based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CgkLZoneProxiedCall_Type.__name__ = "Integer32"
_CgkLZoneProxiedCall_Object = MibTableColumn
cgkLZoneProxiedCall = _CgkLZoneProxiedCall_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 8),
    _CgkLZoneProxiedCall_Type()
)
cgkLZoneProxiedCall.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkLZoneProxiedCall.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgkLZoneProxiedCall.setDescription("This is a bit mask value that specifies what type of calls into or out of the zone are handled by the proxy. It consists of the following bits ORed together none (0), inboundToTerminal (1), inboundToGateway (2), outboundFromTerminal (4), outboundFromGateway (8) When a cisco gatekeeper receives an LRQ and the call type matches that specified by a bit set in this bit mask, then the gatekeeper returns the call signal address of the proxy end point otherwise it returns the call signal address of the destination endpoint.")


class _CgkLZoneProxiedCallBits_Type(Bits):
    """Custom type cgkLZoneProxiedCallBits based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("inboundToTerminal", 0),
          ("inboundToGateway", 1),
          ("outboundFromTerminal", 2),
          ("outboundFromGateway", 3),
          ("inboundToMcu", 4),
          ("outboundFromMcu", 5))
    )

_CgkLZoneProxiedCallBits_Type.__name__ = "Bits"
_CgkLZoneProxiedCallBits_Object = MibTableColumn
cgkLZoneProxiedCallBits = _CgkLZoneProxiedCallBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 9),
    _CgkLZoneProxiedCallBits_Type()
)
cgkLZoneProxiedCallBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkLZoneProxiedCallBits.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneProxiedCallBits.setDescription("These bits specify what type of calls into or out of the zone are handled by the proxy. When a cisco gatekeeper receives an LRQ and the call type matches that specified by a bit set in this bit mask, then the gatekeeper returns the call signal address of the proxy end point otherwise it returns the call signal address of the destination endpoint.")
_CgkLZoneTotalConcurrentCalls_Type = Gauge32
_CgkLZoneTotalConcurrentCalls_Object = MibTableColumn
cgkLZoneTotalConcurrentCalls = _CgkLZoneTotalConcurrentCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 3, 1, 10),
    _CgkLZoneTotalConcurrentCalls_Type()
)
cgkLZoneTotalConcurrentCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneTotalConcurrentCalls.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneTotalConcurrentCalls.setDescription("The number of concurrent calls on a zone basis.")
_CgkZoneStats_ObjectIdentity = ObjectIdentity
cgkZoneStats = _CgkZoneStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4)
)
_CgkLocalZoneStatsAdmissionTable_Object = MibTable
cgkLocalZoneStatsAdmissionTable = _CgkLocalZoneStatsAdmissionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsAdmissionTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsAdmissionTable.setDescription("This table contains the information about Admission statistics data for a local zone managed by this Gatekeeper. If cgkZoneLocalZone is 'false' for a particular zone, there will be no entry in this table for that cgkZoneIndex.")
_CgkLocalZoneStatsAdmissionTableEntry_Object = MibTableRow
cgkLocalZoneStatsAdmissionTableEntry = _CgkLocalZoneStatsAdmissionTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1, 1)
)
cgkLocalZoneStatsAdmissionTableEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsAdmissionTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsAdmissionTableEntry.setDescription("An entry in the cgkLocalZoneStatsAdmissionTable.")
_CgkLZoneStatsAdmissionRequests_Type = Counter32
_CgkLZoneStatsAdmissionRequests_Object = MibTableColumn
cgkLZoneStatsAdmissionRequests = _CgkLZoneStatsAdmissionRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1, 1, 1),
    _CgkLZoneStatsAdmissionRequests_Type()
)
cgkLZoneStatsAdmissionRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsAdmissionRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsAdmissionRequests.setDescription("The number of Admission Requests received for the local zone. Represents the sum of ARQ's received from both the originating and terminating endpoints for the local zone.")
_CgkLZoneStatsOriginAdmissionRequests_Type = Counter32
_CgkLZoneStatsOriginAdmissionRequests_Object = MibTableColumn
cgkLZoneStatsOriginAdmissionRequests = _CgkLZoneStatsOriginAdmissionRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1, 1, 2),
    _CgkLZoneStatsOriginAdmissionRequests_Type()
)
cgkLZoneStatsOriginAdmissionRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginAdmissionRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginAdmissionRequests.setDescription("The number of Admission Requests received from the Originating endpoint for the local zone.")
_CgkLZoneStatsOriginAdmissionConfirms_Type = Counter32
_CgkLZoneStatsOriginAdmissionConfirms_Object = MibTableColumn
cgkLZoneStatsOriginAdmissionConfirms = _CgkLZoneStatsOriginAdmissionConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1, 1, 3),
    _CgkLZoneStatsOriginAdmissionConfirms_Type()
)
cgkLZoneStatsOriginAdmissionConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginAdmissionConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginAdmissionConfirms.setDescription("The number of Admission Confirms sent to the Originating endpoint for the local zone.")
_CgkLZoneStatsOriginAdmissionRejects_Type = Counter32
_CgkLZoneStatsOriginAdmissionRejects_Object = MibTableColumn
cgkLZoneStatsOriginAdmissionRejects = _CgkLZoneStatsOriginAdmissionRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1, 1, 4),
    _CgkLZoneStatsOriginAdmissionRejects_Type()
)
cgkLZoneStatsOriginAdmissionRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginAdmissionRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginAdmissionRejects.setDescription("The number of Admission Rejects sent to the Originating endpoint for the local zone.")
_CgkLZoneStatsOriginTotalConcurrentCalls_Type = Gauge32
_CgkLZoneStatsOriginTotalConcurrentCalls_Object = MibTableColumn
cgkLZoneStatsOriginTotalConcurrentCalls = _CgkLZoneStatsOriginTotalConcurrentCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 1, 1, 5),
    _CgkLZoneStatsOriginTotalConcurrentCalls_Type()
)
cgkLZoneStatsOriginTotalConcurrentCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginTotalConcurrentCalls.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsOriginTotalConcurrentCalls.setDescription("The number of concurrent originating calls on a zone basis. When this Gatekeeper is under cluster then this parameter represents the total originating calls in the cluster.")
_CgkLocalZoneStatsLocationTable_Object = MibTable
cgkLocalZoneStatsLocationTable = _CgkLocalZoneStatsLocationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsLocationTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsLocationTable.setDescription("This table contains the information about Location statistics data for a local zone managed by this Gatekeeper. If cgkZoneLocalZone is 'false' for a particular zone, there will be no entry in this table for that cgkZoneIndex.")
_CgkLocalZoneStatsLocationTableEntry_Object = MibTableRow
cgkLocalZoneStatsLocationTableEntry = _CgkLocalZoneStatsLocationTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2, 1)
)
cgkLocalZoneStatsLocationTableEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsLocationTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsLocationTableEntry.setDescription("An entry in the cgkLocalZoneStatsLocationTable.")
_CgkLZoneStatsSentLocationRequests_Type = Counter32
_CgkLZoneStatsSentLocationRequests_Object = MibTableColumn
cgkLZoneStatsSentLocationRequests = _CgkLZoneStatsSentLocationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2, 1, 1),
    _CgkLZoneStatsSentLocationRequests_Type()
)
cgkLZoneStatsSentLocationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentLocationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentLocationRequests.setDescription("The number of Location Requests sent for the local zone.")
_CgkLZoneStatsRcvdLocationConfirms_Type = Counter32
_CgkLZoneStatsRcvdLocationConfirms_Object = MibTableColumn
cgkLZoneStatsRcvdLocationConfirms = _CgkLZoneStatsRcvdLocationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2, 1, 2),
    _CgkLZoneStatsRcvdLocationConfirms_Type()
)
cgkLZoneStatsRcvdLocationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdLocationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdLocationConfirms.setDescription("The number of Location Confirms received for the local zone.")
_CgkLZoneStatsSentLocationConfirms_Type = Counter32
_CgkLZoneStatsSentLocationConfirms_Object = MibTableColumn
cgkLZoneStatsSentLocationConfirms = _CgkLZoneStatsSentLocationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2, 1, 3),
    _CgkLZoneStatsSentLocationConfirms_Type()
)
cgkLZoneStatsSentLocationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentLocationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentLocationConfirms.setDescription("The number of Location Confirms sent for the local zone.")
_CgkLZoneStatsRcvdLocationRejects_Type = Counter32
_CgkLZoneStatsRcvdLocationRejects_Object = MibTableColumn
cgkLZoneStatsRcvdLocationRejects = _CgkLZoneStatsRcvdLocationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2, 1, 4),
    _CgkLZoneStatsRcvdLocationRejects_Type()
)
cgkLZoneStatsRcvdLocationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdLocationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdLocationRejects.setDescription("The number of Location Rejects received for the local zone.")
_CgkLZoneStatsSentLocationRejects_Type = Counter32
_CgkLZoneStatsSentLocationRejects_Object = MibTableColumn
cgkLZoneStatsSentLocationRejects = _CgkLZoneStatsSentLocationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 2, 1, 5),
    _CgkLZoneStatsSentLocationRejects_Type()
)
cgkLZoneStatsSentLocationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentLocationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentLocationRejects.setDescription("The number of Location Rejects sent for the local zone.")
_CgkLocalZoneStatsRegistrationTable_Object = MibTable
cgkLocalZoneStatsRegistrationTable = _CgkLocalZoneStatsRegistrationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsRegistrationTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsRegistrationTable.setDescription("This table contains the information about Registration statistics data for a local zone managed by this Gatekeeper. If cgkZoneLocalZone is 'false' for a particular zone, there will be no entry in this table for that cgkZoneIndex.")
_CgkLocalZoneStatsRegistrationTableEntry_Object = MibTableRow
cgkLocalZoneStatsRegistrationTableEntry = _CgkLocalZoneStatsRegistrationTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3, 1)
)
cgkLocalZoneStatsRegistrationTableEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsRegistrationTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsRegistrationTableEntry.setDescription("An entry in the cgkLocalZoneStatsRegistrationTable.")
_CgkLZoneStatsFullRegistrationRequests_Type = Counter32
_CgkLZoneStatsFullRegistrationRequests_Object = MibTableColumn
cgkLZoneStatsFullRegistrationRequests = _CgkLZoneStatsFullRegistrationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3, 1, 1),
    _CgkLZoneStatsFullRegistrationRequests_Type()
)
cgkLZoneStatsFullRegistrationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsFullRegistrationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsFullRegistrationRequests.setDescription("The number of Full Registration Requests received for the local zone.")
_CgkLZoneStatsLightRegistrationRequests_Type = Counter32
_CgkLZoneStatsLightRegistrationRequests_Object = MibTableColumn
cgkLZoneStatsLightRegistrationRequests = _CgkLZoneStatsLightRegistrationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3, 1, 2),
    _CgkLZoneStatsLightRegistrationRequests_Type()
)
cgkLZoneStatsLightRegistrationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsLightRegistrationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsLightRegistrationRequests.setDescription("The number of Lightweight Registration Requests received for the local zone.")
_CgkLZoneStatsRegistrationConfirms_Type = Counter32
_CgkLZoneStatsRegistrationConfirms_Object = MibTableColumn
cgkLZoneStatsRegistrationConfirms = _CgkLZoneStatsRegistrationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3, 1, 3),
    _CgkLZoneStatsRegistrationConfirms_Type()
)
cgkLZoneStatsRegistrationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRegistrationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRegistrationConfirms.setDescription("The number of Registration Confirms sent for the local zone.")
_CgkLZoneStatsRegistrationRejects_Type = Counter32
_CgkLZoneStatsRegistrationRejects_Object = MibTableColumn
cgkLZoneStatsRegistrationRejects = _CgkLZoneStatsRegistrationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3, 1, 4),
    _CgkLZoneStatsRegistrationRejects_Type()
)
cgkLZoneStatsRegistrationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRegistrationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRegistrationRejects.setDescription("The number of Registration Rejects sent for the local zone.")
_CgkLZoneStatsRegisteredEndpoints_Type = Counter32
_CgkLZoneStatsRegisteredEndpoints_Object = MibTableColumn
cgkLZoneStatsRegisteredEndpoints = _CgkLZoneStatsRegisteredEndpoints_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 3, 1, 5),
    _CgkLZoneStatsRegisteredEndpoints_Type()
)
cgkLZoneStatsRegisteredEndpoints.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRegisteredEndpoints.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRegisteredEndpoints.setDescription("The number of currently active real registered endpoints for the local zone.")
_CgkLocalZoneStatsUnRegistrationTable_Object = MibTable
cgkLocalZoneStatsUnRegistrationTable = _CgkLocalZoneStatsUnRegistrationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4)
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsUnRegistrationTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsUnRegistrationTable.setDescription("This table contains the information about UnRegistration statistics data for a local zone managed by this Gatekeeper. If cgkZoneLocalZone is 'false' for a particular zone, there will be no entry in this table for that cgkZoneIndex.")
_CgkLocalZoneStatsUnRegistrationTableEntry_Object = MibTableRow
cgkLocalZoneStatsUnRegistrationTableEntry = _CgkLocalZoneStatsUnRegistrationTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1)
)
cgkLocalZoneStatsUnRegistrationTableEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsUnRegistrationTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsUnRegistrationTableEntry.setDescription("An entry in the cgkLocalZoneStatsUnRegistrationTable.")
_CgkLZoneStatsRcvdUnregistrationRequests_Type = Counter32
_CgkLZoneStatsRcvdUnregistrationRequests_Object = MibTableColumn
cgkLZoneStatsRcvdUnregistrationRequests = _CgkLZoneStatsRcvdUnregistrationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 1),
    _CgkLZoneStatsRcvdUnregistrationRequests_Type()
)
cgkLZoneStatsRcvdUnregistrationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdUnregistrationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdUnregistrationRequests.setDescription("The number of Unregistration Requests received for the local zone.")
_CgkLZoneStatsSentUnregistrationRequests_Type = Counter32
_CgkLZoneStatsSentUnregistrationRequests_Object = MibTableColumn
cgkLZoneStatsSentUnregistrationRequests = _CgkLZoneStatsSentUnregistrationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 2),
    _CgkLZoneStatsSentUnregistrationRequests_Type()
)
cgkLZoneStatsSentUnregistrationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentUnregistrationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentUnregistrationRequests.setDescription("The number of Unregistration Requests sent for the local zone.")
_CgkLZoneStatsTimeoutSentUnregistrationRequests_Type = Counter32
_CgkLZoneStatsTimeoutSentUnregistrationRequests_Object = MibTableColumn
cgkLZoneStatsTimeoutSentUnregistrationRequests = _CgkLZoneStatsTimeoutSentUnregistrationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 3),
    _CgkLZoneStatsTimeoutSentUnregistrationRequests_Type()
)
cgkLZoneStatsTimeoutSentUnregistrationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsTimeoutSentUnregistrationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsTimeoutSentUnregistrationRequests.setDescription("The number of forced Unregistration Requests sent for the local zone due to Timeout.")
_CgkLZoneStatsRcvdUnregistrationConfirms_Type = Counter32
_CgkLZoneStatsRcvdUnregistrationConfirms_Object = MibTableColumn
cgkLZoneStatsRcvdUnregistrationConfirms = _CgkLZoneStatsRcvdUnregistrationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 4),
    _CgkLZoneStatsRcvdUnregistrationConfirms_Type()
)
cgkLZoneStatsRcvdUnregistrationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdUnregistrationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdUnregistrationConfirms.setDescription("The number of Unregistration Confirms received for the local zone.")
_CgkLZoneStatsSentUnregistrationConfirms_Type = Counter32
_CgkLZoneStatsSentUnregistrationConfirms_Object = MibTableColumn
cgkLZoneStatsSentUnregistrationConfirms = _CgkLZoneStatsSentUnregistrationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 5),
    _CgkLZoneStatsSentUnregistrationConfirms_Type()
)
cgkLZoneStatsSentUnregistrationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentUnregistrationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentUnregistrationConfirms.setDescription("The number of Unregistration Confirms sent for the local zone.")
_CgkLZoneStatsRcvdUnregistrationRejects_Type = Counter32
_CgkLZoneStatsRcvdUnregistrationRejects_Object = MibTableColumn
cgkLZoneStatsRcvdUnregistrationRejects = _CgkLZoneStatsRcvdUnregistrationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 6),
    _CgkLZoneStatsRcvdUnregistrationRejects_Type()
)
cgkLZoneStatsRcvdUnregistrationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdUnregistrationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdUnregistrationRejects.setDescription("The number of Unregistration Rejects received for the local zone.")
_CgkLZoneStatsSentUnregistrationRejects_Type = Counter32
_CgkLZoneStatsSentUnregistrationRejects_Object = MibTableColumn
cgkLZoneStatsSentUnregistrationRejects = _CgkLZoneStatsSentUnregistrationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 4, 1, 7),
    _CgkLZoneStatsSentUnregistrationRejects_Type()
)
cgkLZoneStatsSentUnregistrationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentUnregistrationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentUnregistrationRejects.setDescription("The number of Unregistration Rejects sent for the local zone.")
_CgkLocalZoneStatsDisengageTable_Object = MibTable
cgkLocalZoneStatsDisengageTable = _CgkLocalZoneStatsDisengageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5)
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsDisengageTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsDisengageTable.setDescription("This table contains the information about Disengage statistics data for a local zone managed by this Gatekeeper. If cgkZoneLocalZone is 'false' for a particular zone, there will be no entry in this table for that cgkZoneIndex.")
_CgkLocalZoneStatsDisengageTableEntry_Object = MibTableRow
cgkLocalZoneStatsDisengageTableEntry = _CgkLocalZoneStatsDisengageTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1)
)
cgkLocalZoneStatsDisengageTableEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkZoneIndex"),
)
if mibBuilder.loadTexts:
    cgkLocalZoneStatsDisengageTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneStatsDisengageTableEntry.setDescription("An entry in the cgkLocalZoneStatsDisengageTable.")
_CgkLZoneStatsRcvdDisengageRequests_Type = Counter32
_CgkLZoneStatsRcvdDisengageRequests_Object = MibTableColumn
cgkLZoneStatsRcvdDisengageRequests = _CgkLZoneStatsRcvdDisengageRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1, 1),
    _CgkLZoneStatsRcvdDisengageRequests_Type()
)
cgkLZoneStatsRcvdDisengageRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdDisengageRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdDisengageRequests.setDescription("The number of Disengage Requests received for the local zone.")
_CgkLZoneStatsSentDisengageRequests_Type = Counter32
_CgkLZoneStatsSentDisengageRequests_Object = MibTableColumn
cgkLZoneStatsSentDisengageRequests = _CgkLZoneStatsSentDisengageRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1, 2),
    _CgkLZoneStatsSentDisengageRequests_Type()
)
cgkLZoneStatsSentDisengageRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentDisengageRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentDisengageRequests.setDescription("The number of Disengage Requests sent for the local zone.")
_CgkLZoneStatsRcvdDisengageConfirms_Type = Counter32
_CgkLZoneStatsRcvdDisengageConfirms_Object = MibTableColumn
cgkLZoneStatsRcvdDisengageConfirms = _CgkLZoneStatsRcvdDisengageConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1, 3),
    _CgkLZoneStatsRcvdDisengageConfirms_Type()
)
cgkLZoneStatsRcvdDisengageConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdDisengageConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdDisengageConfirms.setDescription("The number of Disengage Confirms received for the local zone.")
_CgkLZoneStatsSentDisengageConfirms_Type = Counter32
_CgkLZoneStatsSentDisengageConfirms_Object = MibTableColumn
cgkLZoneStatsSentDisengageConfirms = _CgkLZoneStatsSentDisengageConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1, 4),
    _CgkLZoneStatsSentDisengageConfirms_Type()
)
cgkLZoneStatsSentDisengageConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentDisengageConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentDisengageConfirms.setDescription("The number of Disengage Confirms sent for the local zone.")
_CgkLZoneStatsRcvdDisengageRejects_Type = Counter32
_CgkLZoneStatsRcvdDisengageRejects_Object = MibTableColumn
cgkLZoneStatsRcvdDisengageRejects = _CgkLZoneStatsRcvdDisengageRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1, 5),
    _CgkLZoneStatsRcvdDisengageRejects_Type()
)
cgkLZoneStatsRcvdDisengageRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdDisengageRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsRcvdDisengageRejects.setDescription("The number of Disengage Rejects received for the local zone.")
_CgkLZoneStatsSentDisengageRejects_Type = Counter32
_CgkLZoneStatsSentDisengageRejects_Object = MibTableColumn
cgkLZoneStatsSentDisengageRejects = _CgkLZoneStatsSentDisengageRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 4, 5, 1, 6),
    _CgkLZoneStatsSentDisengageRejects_Type()
)
cgkLZoneStatsSentDisengageRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentDisengageRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkLZoneStatsSentDisengageRejects.setDescription("The number of Disengage Rejects sent for the local zone.")
_CgkRemoteZone_ObjectIdentity = ObjectIdentity
cgkRemoteZone = _CgkRemoteZone_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 5)
)


class _CgkRZoneTotalBandwidth_Type(Integer32):
    """Custom type cgkRZoneTotalBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1000000000),
    )


_CgkRZoneTotalBandwidth_Type.__name__ = "Integer32"
_CgkRZoneTotalBandwidth_Object = MibScalar
cgkRZoneTotalBandwidth = _CgkRZoneTotalBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 5, 1),
    _CgkRZoneTotalBandwidth_Type()
)
cgkRZoneTotalBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkRZoneTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkRZoneTotalBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkRZoneTotalBandwidth.setDescription("The maximum bidirectional bandwidth which a remote gatekeeper can allocate to all calls to the zone, supported by it. A value of -1 indicates no bandwidth limitation has been set, and the value defined by cgkMIBDefaultTotalBandwidth is used.")


class _CgkRZoneAllocTotalBandwidth_Type(Gauge32):
    """Custom type cgkRZoneAllocTotalBandwidth based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000000),
    )


_CgkRZoneAllocTotalBandwidth_Type.__name__ = "Gauge32"
_CgkRZoneAllocTotalBandwidth_Object = MibScalar
cgkRZoneAllocTotalBandwidth = _CgkRZoneAllocTotalBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 1, 5, 2),
    _CgkRZoneAllocTotalBandwidth_Type()
)
cgkRZoneAllocTotalBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkRZoneAllocTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkRZoneAllocTotalBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkRZoneAllocTotalBandwidth.setDescription("The total bidirectional bandwidth allocated by the gatekeeper to the active calls. If cgkRZoneTotalBandwidth is configured and not equal to -1, then this value will not exceed the value of cgkRZoneTotalBandwidth. The value 0 indicates that currently there are no remote zone bandwidth allocated.")
_CgkHistory_ObjectIdentity = ObjectIdentity
cgkHistory = _CgkHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2)
)


class _CgkHistoryMaxEventEntries_Type(Integer32):
    """Custom type cgkHistoryMaxEventEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CgkHistoryMaxEventEntries_Type.__name__ = "Integer32"
_CgkHistoryMaxEventEntries_Object = MibScalar
cgkHistoryMaxEventEntries = _CgkHistoryMaxEventEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 1),
    _CgkHistoryMaxEventEntries_Type()
)
cgkHistoryMaxEventEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkHistoryMaxEventEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryMaxEventEntries.setDescription("The maximum number of entries that can be held in cgkHistoryEventTable. The default value for this object is 20.")
_CgkHistoryEventTable_Object = MibTable
cgkHistoryEventTable = _CgkHistoryEventTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cgkHistoryEventTable.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventTable.setDescription("The table contains a history of notification events which occurred during Gatekeeper operation.")
_CgkHistoryEventEntry_Object = MibTableRow
cgkHistoryEventEntry = _CgkHistoryEventEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1)
)
cgkHistoryEventEntry.setIndexNames(
    (0, "CISCO-GATEKEEPER-MIB", "cgkHistoryEventIndex"),
)
if mibBuilder.loadTexts:
    cgkHistoryEventEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventEntry.setDescription("Information about a notification event on this Gatekeeper.")


class _CgkHistoryEventIndex_Type(Integer32):
    """Custom type cgkHistoryEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CgkHistoryEventIndex_Type.__name__ = "Integer32"
_CgkHistoryEventIndex_Object = MibTableColumn
cgkHistoryEventIndex = _CgkHistoryEventIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 1),
    _CgkHistoryEventIndex_Type()
)
cgkHistoryEventIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgkHistoryEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing events. When it reaches the maximum value, an extremely unlikely event, the agent wraps the value back to 1 and may flush existing entries.")


class _CgkHistoryEventType_Type(Integer32):
    """Custom type cgkHistoryEventType based on Integer32"""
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
          ("register", 2),
          ("unregister", 3),
          ("unregisterForced", 4),
          ("overload", 5))
    )


_CgkHistoryEventType_Type.__name__ = "Integer32"
_CgkHistoryEventType_Object = MibTableColumn
cgkHistoryEventType = _CgkHistoryEventType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 2),
    _CgkHistoryEventType_Type()
)
cgkHistoryEventType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventType.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventType.setDescription("The object indicates the event that occurred. other - An event other than the ones listed below. register - A full RRQ was received by the gatekeeper to register a previously unregistered endpoint. unregister - An endpoint was unregistered because it sent a URQ to the gatekeeper. unregisterForced - The gatekeeper sent a URQ to the endpoint. overload - The gatekeeper has detected sustained overload. A sustained overload condition will cause the gatekeeper to reject calls.")
_CgkHistoryEventTime_Type = TimeStamp
_CgkHistoryEventTime_Object = MibTableColumn
cgkHistoryEventTime = _CgkHistoryEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 3),
    _CgkHistoryEventTime_Type()
)
cgkHistoryEventTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventTime.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventTime.setDescription("The value of sysUpTime when the running configuration when the event occurred.")
_CgkHistoryEventText_Type = DisplayString
_CgkHistoryEventText_Object = MibTableColumn
cgkHistoryEventText = _CgkHistoryEventText_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 4),
    _CgkHistoryEventText_Type()
)
cgkHistoryEventText.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventText.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventText.setDescription("The object indicates the event reason for the current or last event. It should be used only for direct, human-readable display and only if a management station is unable to decode the value of cgkHistoryEventType.")


class _CgkHistoryEventEndpointType_Type(Integer32):
    """Custom type cgkHistoryEventEndpointType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("other", 2),
          ("gatekeeper", 3),
          ("gateway", 4),
          ("mcu", 5),
          ("terminal", 6),
          ("proxy", 7))
    )


_CgkHistoryEventEndpointType_Type.__name__ = "Integer32"
_CgkHistoryEventEndpointType_Object = MibTableColumn
cgkHistoryEventEndpointType = _CgkHistoryEventEndpointType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 5),
    _CgkHistoryEventEndpointType_Type()
)
cgkHistoryEventEndpointType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointType.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointType.setDescription("The type of the endpoint that triggered the register or unregister event. none - No endpoint is associated with this event. other - An endpoint type other than the ones listed below. gatekeeper - The endpoint is a Gatekeeper. gateway - The endpoint is a Gateway (and not a proxy). mcu - The endpoint is a Multipoint Control Unit. terminal - The endpoint is an H.323 terminal. proxy - The endpoint is a Proxy.")
_CgkHistoryEventEndpointAddrTag_Type = CgkNAddressTag
_CgkHistoryEventEndpointAddrTag_Object = MibTableColumn
cgkHistoryEventEndpointAddrTag = _CgkHistoryEventEndpointAddrTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 6),
    _CgkHistoryEventEndpointAddrTag_Type()
)
cgkHistoryEventEndpointAddrTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointAddrTag.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointAddrTag.setDescription("The type of network address associated with the endpoint that triggered the register or unregister event. This field is not valid for other event types.")
_CgkHistoryEventEndpointAddress_Type = CgkNAddress
_CgkHistoryEventEndpointAddress_Object = MibTableColumn
cgkHistoryEventEndpointAddress = _CgkHistoryEventEndpointAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 7),
    _CgkHistoryEventEndpointAddress_Type()
)
cgkHistoryEventEndpointAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointAddress.setDescription("The network address associated with the endpoint that triggered the register or unregister event. This field is not valid for other event types.")
_CgkHistoryEventEndpointH323id_Type = SnmpAdminString
_CgkHistoryEventEndpointH323id_Object = MibTableColumn
cgkHistoryEventEndpointH323id = _CgkHistoryEventEndpointH323id_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 2, 2, 1, 8),
    _CgkHistoryEventEndpointH323id_Type()
)
cgkHistoryEventEndpointH323id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointH323id.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventEndpointH323id.setDescription("The H323 ID of the endpoint associated with the register or unregister event. This field is not valid for other event types.")
_CgkGeneralConfig_ObjectIdentity = ObjectIdentity
cgkGeneralConfig = _CgkGeneralConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 3)
)


class _CgkMIBEnableEventNotification_Type(TruthValue):
    """Custom type cgkMIBEnableEventNotification based on TruthValue"""
    defaultValue = 2


_CgkMIBEnableEventNotification_Type.__name__ = "TruthValue"
_CgkMIBEnableEventNotification_Object = MibScalar
cgkMIBEnableEventNotification = _CgkMIBEnableEventNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 3, 1),
    _CgkMIBEnableEventNotification_Type()
)
cgkMIBEnableEventNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkMIBEnableEventNotification.setStatus("current")
if mibBuilder.loadTexts:
    cgkMIBEnableEventNotification.setDescription("Indicates whether or not an Event Alarm Notification will be generated by the Gatekeeper. A false value will prevent the Gatekeeper from generating the notification.")


class _CgkMIBDefaultTotalBandwidth_Type(Integer32):
    """Custom type cgkMIBDefaultTotalBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1000000000),
    )


_CgkMIBDefaultTotalBandwidth_Type.__name__ = "Integer32"
_CgkMIBDefaultTotalBandwidth_Object = MibScalar
cgkMIBDefaultTotalBandwidth = _CgkMIBDefaultTotalBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 3, 2),
    _CgkMIBDefaultTotalBandwidth_Type()
)
cgkMIBDefaultTotalBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkMIBDefaultTotalBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkMIBDefaultTotalBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkMIBDefaultTotalBandwidth.setDescription("The value of this object represents the maximum bi-directional bandwidth which can be allocated by a gatekeeper for call connections in a zone. When no value has been assigned to a particular cgkLZoneTotalBandwidth entry i.e. its value is -1, the value of this object is used for the maximum bi-directional bandwidth of the call connections in that zone. Value must be greater than or equal to the value specified in cgkMIBDefaultInterZoneBandwith. A value of -1 indicates no bandwidth limitation has been set.")


class _CgkMIBDefaultInterzoneBandwidth_Type(Integer32):
    """Custom type cgkMIBDefaultInterzoneBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1000000000),
    )


_CgkMIBDefaultInterzoneBandwidth_Type.__name__ = "Integer32"
_CgkMIBDefaultInterzoneBandwidth_Object = MibScalar
cgkMIBDefaultInterzoneBandwidth = _CgkMIBDefaultInterzoneBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 3, 3),
    _CgkMIBDefaultInterzoneBandwidth_Type()
)
cgkMIBDefaultInterzoneBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkMIBDefaultInterzoneBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkMIBDefaultInterzoneBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkMIBDefaultInterzoneBandwidth.setDescription("The value of this object represents the maximum bi-directional bandwidth which can be allocated by a gatekeeper for call connections from one zone to other zones. When no value has been assigned to a particular cgkLZoneInterzoneBandwidth entry i.e. its value is -1, the value of this object is used for the maximum bi-directional bandwidth of the call connections between that zone and other zones. Value must be less than or equal to the value specified in cgkMIBDefaultTotalBandwith. A value of -1 indicates no bandwidth limitation has been set.")


class _CgkMIBDefaultSessionBandwidth_Type(Integer32):
    """Custom type cgkMIBDefaultSessionBandwidth based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 50000),
    )


_CgkMIBDefaultSessionBandwidth_Type.__name__ = "Integer32"
_CgkMIBDefaultSessionBandwidth_Object = MibScalar
cgkMIBDefaultSessionBandwidth = _CgkMIBDefaultSessionBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 3, 4),
    _CgkMIBDefaultSessionBandwidth_Type()
)
cgkMIBDefaultSessionBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgkMIBDefaultSessionBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cgkMIBDefaultSessionBandwidth.setUnits("100 bps")
if mibBuilder.loadTexts:
    cgkMIBDefaultSessionBandwidth.setDescription("When no value has been assigned to a particular cgkLZoneSessionBandwidth entry i.e. its value is -1, then this value defines the maximum bidirectional bandwidth which a gatekeeper can allocate to a call in that zone. This value represents the total bidirectional data flow in units of hundreds bits per second (bps). A value of 10 is 1000bps. A value of -1 indicates no bandwidth limitation has been set.")
_CgkGeneralStats_ObjectIdentity = ObjectIdentity
cgkGeneralStats = _CgkGeneralStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4)
)
_CgkStatsAdmissionRequests_Type = Counter32
_CgkStatsAdmissionRequests_Object = MibScalar
cgkStatsAdmissionRequests = _CgkStatsAdmissionRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 1),
    _CgkStatsAdmissionRequests_Type()
)
cgkStatsAdmissionRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsAdmissionRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsAdmissionRequests.setDescription("The total number of Admission Requests received by the Gatekeeper. Represents the sum of ARQ's received from both the originating and terminating endpoint.")
_CgkStatsOriginAdmissionRequests_Type = Counter32
_CgkStatsOriginAdmissionRequests_Object = MibScalar
cgkStatsOriginAdmissionRequests = _CgkStatsOriginAdmissionRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 2),
    _CgkStatsOriginAdmissionRequests_Type()
)
cgkStatsOriginAdmissionRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsOriginAdmissionRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsOriginAdmissionRequests.setDescription("The number of Admission Requests received from the Originating endpoint for the Gatekeeper.")
_CgkStatsAdmissionConfirms_Type = Counter32
_CgkStatsAdmissionConfirms_Object = MibScalar
cgkStatsAdmissionConfirms = _CgkStatsAdmissionConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 3),
    _CgkStatsAdmissionConfirms_Type()
)
cgkStatsAdmissionConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsAdmissionConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsAdmissionConfirms.setDescription("The number of Admission Confirms sent by the Gatekeeper.")
_CgkStatsOriginAdmissionConfirms_Type = Counter32
_CgkStatsOriginAdmissionConfirms_Object = MibScalar
cgkStatsOriginAdmissionConfirms = _CgkStatsOriginAdmissionConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 4),
    _CgkStatsOriginAdmissionConfirms_Type()
)
cgkStatsOriginAdmissionConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsOriginAdmissionConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsOriginAdmissionConfirms.setDescription("The number of Admission Confirms sent to the Originating endpoint by the Gatekeeper.")
_CgkStatsAdmissionRejects_Type = Counter32
_CgkStatsAdmissionRejects_Object = MibScalar
cgkStatsAdmissionRejects = _CgkStatsAdmissionRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 5),
    _CgkStatsAdmissionRejects_Type()
)
cgkStatsAdmissionRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsAdmissionRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsAdmissionRejects.setDescription("The number of Admission Rejects sent by the Gatekeeper.")
_CgkStatsOriginAdmissionRejects_Type = Counter32
_CgkStatsOriginAdmissionRejects_Object = MibScalar
cgkStatsOriginAdmissionRejects = _CgkStatsOriginAdmissionRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 6),
    _CgkStatsOriginAdmissionRejects_Type()
)
cgkStatsOriginAdmissionRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsOriginAdmissionRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsOriginAdmissionRejects.setDescription("The number of Admission Rejects sent to the Originating endpoint by the Gatekeeper.")
_CgkStatsTotalConcurrentCalls_Type = Gauge32
_CgkStatsTotalConcurrentCalls_Object = MibScalar
cgkStatsTotalConcurrentCalls = _CgkStatsTotalConcurrentCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 7),
    _CgkStatsTotalConcurrentCalls_Type()
)
cgkStatsTotalConcurrentCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsTotalConcurrentCalls.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsTotalConcurrentCalls.setDescription("The number of concurrent calls on the Gatekeeper. This counter is incremented when ACF is sent for a particular Admission Request and decremented when DRQ is sent or received by the Gatekeeper.")
_CgkStatsOriginTotalConcurrentCalls_Type = Gauge32
_CgkStatsOriginTotalConcurrentCalls_Object = MibScalar
cgkStatsOriginTotalConcurrentCalls = _CgkStatsOriginTotalConcurrentCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 8),
    _CgkStatsOriginTotalConcurrentCalls_Type()
)
cgkStatsOriginTotalConcurrentCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsOriginTotalConcurrentCalls.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsOriginTotalConcurrentCalls.setDescription("The number of concurrent originating calls on the Gatekeeper.")
_CgkStatsRcvdLocationRequests_Type = Counter32
_CgkStatsRcvdLocationRequests_Object = MibScalar
cgkStatsRcvdLocationRequests = _CgkStatsRcvdLocationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 9),
    _CgkStatsRcvdLocationRequests_Type()
)
cgkStatsRcvdLocationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRcvdLocationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRcvdLocationRequests.setDescription("The number of Location Requests received by the Gatekeeper.")
_CgkStatsSentLocationRequests_Type = Counter32
_CgkStatsSentLocationRequests_Object = MibScalar
cgkStatsSentLocationRequests = _CgkStatsSentLocationRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 10),
    _CgkStatsSentLocationRequests_Type()
)
cgkStatsSentLocationRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsSentLocationRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsSentLocationRequests.setDescription("The number of Location Requests sent by the Gatekeeper.")
_CgkStatsRcvdLocationConfirms_Type = Counter32
_CgkStatsRcvdLocationConfirms_Object = MibScalar
cgkStatsRcvdLocationConfirms = _CgkStatsRcvdLocationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 11),
    _CgkStatsRcvdLocationConfirms_Type()
)
cgkStatsRcvdLocationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRcvdLocationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRcvdLocationConfirms.setDescription("The number of Location Confirms received by the Gatekeeper.")
_CgkStatsSentLocationConfirms_Type = Counter32
_CgkStatsSentLocationConfirms_Object = MibScalar
cgkStatsSentLocationConfirms = _CgkStatsSentLocationConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 12),
    _CgkStatsSentLocationConfirms_Type()
)
cgkStatsSentLocationConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsSentLocationConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsSentLocationConfirms.setDescription("The number of Location Confirms sent by the Gatekeeper.")
_CgkStatsRcvdLocationRejects_Type = Counter32
_CgkStatsRcvdLocationRejects_Object = MibScalar
cgkStatsRcvdLocationRejects = _CgkStatsRcvdLocationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 13),
    _CgkStatsRcvdLocationRejects_Type()
)
cgkStatsRcvdLocationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRcvdLocationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRcvdLocationRejects.setDescription("The number of Location Rejects received by the Gatekeeper.")
_CgkStatsSentLocationRejects_Type = Counter32
_CgkStatsSentLocationRejects_Object = MibScalar
cgkStatsSentLocationRejects = _CgkStatsSentLocationRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 14),
    _CgkStatsSentLocationRejects_Type()
)
cgkStatsSentLocationRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsSentLocationRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsSentLocationRejects.setDescription("The number of Location Rejects sent by the Gatekeeper.")
_CgkStatsRegisteredEndpoints_Type = Counter32
_CgkStatsRegisteredEndpoints_Object = MibScalar
cgkStatsRegisteredEndpoints = _CgkStatsRegisteredEndpoints_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 15),
    _CgkStatsRegisteredEndpoints_Type()
)
cgkStatsRegisteredEndpoints.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRegisteredEndpoints.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRegisteredEndpoints.setDescription("The per Gatekeeper level Registered endpoints.")
_CgkStatsRcvdDisengageRequests_Type = Counter32
_CgkStatsRcvdDisengageRequests_Object = MibScalar
cgkStatsRcvdDisengageRequests = _CgkStatsRcvdDisengageRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 16),
    _CgkStatsRcvdDisengageRequests_Type()
)
cgkStatsRcvdDisengageRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRcvdDisengageRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRcvdDisengageRequests.setDescription("The number of Disengage Requests received by the Gatekeeper.")
_CgkStatsSentDisengageRequests_Type = Counter32
_CgkStatsSentDisengageRequests_Object = MibScalar
cgkStatsSentDisengageRequests = _CgkStatsSentDisengageRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 17),
    _CgkStatsSentDisengageRequests_Type()
)
cgkStatsSentDisengageRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsSentDisengageRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsSentDisengageRequests.setDescription("The number of Disengage Requests sent by the Gatekeeper.")
_CgkStatsRcvdDisengageConfirms_Type = Counter32
_CgkStatsRcvdDisengageConfirms_Object = MibScalar
cgkStatsRcvdDisengageConfirms = _CgkStatsRcvdDisengageConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 18),
    _CgkStatsRcvdDisengageConfirms_Type()
)
cgkStatsRcvdDisengageConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRcvdDisengageConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRcvdDisengageConfirms.setDescription("The number of Disengage Confirms received by the Gatekeeper.")
_CgkStatsSentDisengageConfirms_Type = Counter32
_CgkStatsSentDisengageConfirms_Object = MibScalar
cgkStatsSentDisengageConfirms = _CgkStatsSentDisengageConfirms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 19),
    _CgkStatsSentDisengageConfirms_Type()
)
cgkStatsSentDisengageConfirms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsSentDisengageConfirms.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsSentDisengageConfirms.setDescription("The number of Disengage Confirms sent by the Gatekeeper.")
_CgkStatsRcvdDisengageRejects_Type = Counter32
_CgkStatsRcvdDisengageRejects_Object = MibScalar
cgkStatsRcvdDisengageRejects = _CgkStatsRcvdDisengageRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 20),
    _CgkStatsRcvdDisengageRejects_Type()
)
cgkStatsRcvdDisengageRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsRcvdDisengageRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsRcvdDisengageRejects.setDescription("The number of Disengage Rejects received by the Gatekeeper.")
_CgkStatsSentDisengageRejects_Type = Counter32
_CgkStatsSentDisengageRejects_Object = MibScalar
cgkStatsSentDisengageRejects = _CgkStatsSentDisengageRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 1, 4, 21),
    _CgkStatsSentDisengageRejects_Type()
)
cgkStatsSentDisengageRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgkStatsSentDisengageRejects.setStatus("current")
if mibBuilder.loadTexts:
    cgkStatsSentDisengageRejects.setDescription("The number of Disengage Rejects sent by the Gatekeeper.")
_CiscoGatekeeperMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoGatekeeperMIBNotificationPrefix = _CiscoGatekeeperMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 2)
)
_CiscoGatekeeperMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoGatekeeperMIBNotifications = _CiscoGatekeeperMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 2, 0)
)
_CiscoGatekeeperMIBConformance_ObjectIdentity = ObjectIdentity
ciscoGatekeeperMIBConformance = _CiscoGatekeeperMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3)
)
_CiscoGatekeeperMIBCompliance_ObjectIdentity = ObjectIdentity
ciscoGatekeeperMIBCompliance = _CiscoGatekeeperMIBCompliance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 1)
)
_CiscoGatekeeperMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGatekeeperMIBGroups = _CiscoGatekeeperMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2)
)

# Managed Objects groups

cgkZoneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 1)
)
cgkZoneGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneZoneName"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneDomain"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneRasAddressTag"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneRasAddress"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneIrrFrequency"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneLocalZone"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneDefaultSubnetFlags"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneAddressLookupFailures"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneEndpointTimeouts"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneOtherFailures"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneLRQs"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneRowStatus"))
)
if mibBuilder.loadTexts:
    cgkZoneGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneGroup.setDescription("The set of objects a gatekeeper must support for local and remote zones.")

cgkZoneSubnetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 2)
)
cgkZoneSubnetGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetMask"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetFlags"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetRowStatus"))
)
if mibBuilder.loadTexts:
    cgkZoneSubnetGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneSubnetGroup.setDescription("The set of objects a gatekeeper supports for identifying access between zones based on IP subnet.")

cgkLocalZoneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 3)
)
cgkLocalZoneGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkLZoneACFs"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneARJs"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneAllocTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneAllocInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneSessionBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneProxiedCall"))
)
if mibBuilder.loadTexts:
    cgkLocalZoneGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgkLocalZoneGroup.setDescription("The set of objects a gatekeeper must support for a local zone.")

cgkHistoryEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 4)
)
cgkHistoryEventGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkHistoryMaxEventEntries"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventType"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventTime"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventText"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointType"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointAddress"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointAddrTag"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointH323id"),
        ("CISCO-GATEKEEPER-MIB", "cgkMIBEnableEventNotification"))
)
if mibBuilder.loadTexts:
    cgkHistoryEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkHistoryEventGroup.setDescription("The set of objects a gatekeeper supports to record notification events.")

cgkGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 5)
)
cgkGeneralGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkMIBDefaultTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkMIBDefaultInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkMIBDefaultSessionBandwidth"))
)
if mibBuilder.loadTexts:
    cgkGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkGeneralGroup.setDescription("The set of objects a gatekeeper must support for general configuration.")

cgkLocalZoneGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 7)
)
cgkLocalZoneGroupRev1.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkLZoneACFs"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneARJs"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneAllocTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneAllocInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneSessionBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneProxiedCall"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneProxiedCallBits"))
)
if mibBuilder.loadTexts:
    cgkLocalZoneGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgkLocalZoneGroupRev1.setDescription("The set of objects a gatekeeper must support for a local zone.")

cgkLocalZoneGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 8)
)
cgkLocalZoneGroupRev2.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkLZoneACFs"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneARJs"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneAllocTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneAllocInterzoneBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneSessionBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneProxiedCallBits"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneTotalConcurrentCalls"))
)
if mibBuilder.loadTexts:
    cgkLocalZoneGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cgkLocalZoneGroupRev2.setDescription("The set of objects a gatekeeper must support for a local zone.")

cgkZoneMgmtStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 9)
)
cgkZoneMgmtStatsGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsAdmissionRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsOriginAdmissionRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsOriginAdmissionConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsOriginAdmissionRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsOriginTotalConcurrentCalls"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentLocationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdLocationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentLocationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdLocationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentLocationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsFullRegistrationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsLightRegistrationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRegistrationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRegistrationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRegisteredEndpoints"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdUnregistrationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentUnregistrationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsTimeoutSentUnregistrationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdUnregistrationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentUnregistrationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdUnregistrationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentUnregistrationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdDisengageRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentDisengageRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdDisengageConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentDisengageConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsRcvdDisengageRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkLZoneStatsSentDisengageRejects"))
)
if mibBuilder.loadTexts:
    cgkZoneMgmtStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkZoneMgmtStatsGroup.setDescription("The set of objects a gatekeeper must support for zone management statistics.")

cgkGeneralMgmtStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 10)
)
cgkGeneralMgmtStatsGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkStatsAdmissionRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsOriginAdmissionRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsAdmissionConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsOriginAdmissionConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsAdmissionRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsOriginAdmissionRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsTotalConcurrentCalls"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsOriginTotalConcurrentCalls"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRcvdLocationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsSentLocationRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRcvdLocationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsSentLocationConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRcvdLocationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsSentLocationRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRegisteredEndpoints"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRcvdDisengageRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsSentDisengageRequests"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRcvdDisengageConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsSentDisengageConfirms"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsRcvdDisengageRejects"),
        ("CISCO-GATEKEEPER-MIB", "cgkStatsSentDisengageRejects"))
)
if mibBuilder.loadTexts:
    cgkGeneralMgmtStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkGeneralMgmtStatsGroup.setDescription("The set of objects a gatekeeper must support for GK level management statistics.")

cgkRemoteZoneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 11)
)
cgkRemoteZoneGroup.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkRZoneTotalBandwidth"),
        ("CISCO-GATEKEEPER-MIB", "cgkRZoneAllocTotalBandwidth"))
)
if mibBuilder.loadTexts:
    cgkRemoteZoneGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgkRemoteZoneGroup.setDescription("The set of objects a gatekeeper must support for a remote zone.")


# Notification objects

ciscoGatekeeperEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 2, 0, 1)
)
ciscoGatekeeperEvent.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkHistoryEventType"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointType"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointAddrTag"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointAddress"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventEndpointH323id"))
)
if mibBuilder.loadTexts:
    ciscoGatekeeperEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGatekeeperEvent.setDescription("A ciscoGatekeeperEvent is sent whenever a new event is added to the cgkHistoryEventTable.")


# Notifications groups

cgkNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 2, 6)
)
cgkNotificationsGroup.setObjects(
    ("CISCO-GATEKEEPER-MIB", "ciscoGatekeeperEvent")
)
if mibBuilder.loadTexts:
    cgkNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgkNotificationsGroup.setDescription("The set of notification events a gatekeeper supports.")


# Agent capabilities


# Module compliance

cgkGatekeeperCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 1, 1)
)
cgkGatekeeperCompliance.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkLocalZoneGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cgkGatekeeperCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgkGatekeeperCompliance.setDescription("The set of objects required for compliance.")

cgkGatekeeperComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 1, 2)
)
cgkGatekeeperComplianceRev1.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkLocalZoneGroupRev1"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev1.setDescription("The set of objects required for compliance.")

cgkGatekeeperComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 1, 3)
)
cgkGatekeeperComplianceRev2.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkLocalZoneGroupRev2"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev2.setDescription("The set of objects required for compliance.")

cgkGatekeeperComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 1, 4)
)
cgkGatekeeperComplianceRev3.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkLocalZoneGroupRev2"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneMgmtStatsGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralMgmtStatsGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev3.setDescription("The set of objects required for compliance.")

cgkGatekeeperComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 40, 3, 1, 5)
)
cgkGatekeeperComplianceRev4.setObjects(
      *(("CISCO-GATEKEEPER-MIB", "cgkZoneGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneSubnetGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkLocalZoneGroupRev2"),
        ("CISCO-GATEKEEPER-MIB", "cgkHistoryEventGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkZoneMgmtStatsGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkGeneralMgmtStatsGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkNotificationsGroup"),
        ("CISCO-GATEKEEPER-MIB", "cgkRemoteZoneGroup"))
)
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgkGatekeeperComplianceRev4.setDescription("The set of objects required for compliance.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GATEKEEPER-MIB",
    **{"ciscoGatekeeperMIB": ciscoGatekeeperMIB,
       "ciscoGatekeeperMIBObjects": ciscoGatekeeperMIBObjects,
       "cgkZone": cgkZone,
       "cgkZoneTable": cgkZoneTable,
       "cgkZoneEntry": cgkZoneEntry,
       "cgkZoneIndex": cgkZoneIndex,
       "cgkZoneZoneName": cgkZoneZoneName,
       "cgkZoneDomain": cgkZoneDomain,
       "cgkZoneRasAddressTag": cgkZoneRasAddressTag,
       "cgkZoneRasAddress": cgkZoneRasAddress,
       "cgkZoneIrrFrequency": cgkZoneIrrFrequency,
       "cgkZoneLocalZone": cgkZoneLocalZone,
       "cgkZoneDefaultSubnetFlags": cgkZoneDefaultSubnetFlags,
       "cgkZoneAddressLookupFailures": cgkZoneAddressLookupFailures,
       "cgkZoneEndpointTimeouts": cgkZoneEndpointTimeouts,
       "cgkZoneOtherFailures": cgkZoneOtherFailures,
       "cgkZoneLRQs": cgkZoneLRQs,
       "cgkZoneRowStatus": cgkZoneRowStatus,
       "cgkZoneSubnetTable": cgkZoneSubnetTable,
       "cgkZoneSubnetEntry": cgkZoneSubnetEntry,
       "cgkZoneSubnetTag": cgkZoneSubnetTag,
       "cgkZoneSubnetAddress": cgkZoneSubnetAddress,
       "cgkZoneSubnetMask": cgkZoneSubnetMask,
       "cgkZoneSubnetFlags": cgkZoneSubnetFlags,
       "cgkZoneSubnetRowStatus": cgkZoneSubnetRowStatus,
       "cgkLocalZoneTable": cgkLocalZoneTable,
       "cgkLocalZoneEntry": cgkLocalZoneEntry,
       "cgkLZoneACFs": cgkLZoneACFs,
       "cgkLZoneARJs": cgkLZoneARJs,
       "cgkLZoneTotalBandwidth": cgkLZoneTotalBandwidth,
       "cgkLZoneAllocTotalBandwidth": cgkLZoneAllocTotalBandwidth,
       "cgkLZoneInterzoneBandwidth": cgkLZoneInterzoneBandwidth,
       "cgkLZoneAllocInterzoneBandwidth": cgkLZoneAllocInterzoneBandwidth,
       "cgkLZoneSessionBandwidth": cgkLZoneSessionBandwidth,
       "cgkLZoneProxiedCall": cgkLZoneProxiedCall,
       "cgkLZoneProxiedCallBits": cgkLZoneProxiedCallBits,
       "cgkLZoneTotalConcurrentCalls": cgkLZoneTotalConcurrentCalls,
       "cgkZoneStats": cgkZoneStats,
       "cgkLocalZoneStatsAdmissionTable": cgkLocalZoneStatsAdmissionTable,
       "cgkLocalZoneStatsAdmissionTableEntry": cgkLocalZoneStatsAdmissionTableEntry,
       "cgkLZoneStatsAdmissionRequests": cgkLZoneStatsAdmissionRequests,
       "cgkLZoneStatsOriginAdmissionRequests": cgkLZoneStatsOriginAdmissionRequests,
       "cgkLZoneStatsOriginAdmissionConfirms": cgkLZoneStatsOriginAdmissionConfirms,
       "cgkLZoneStatsOriginAdmissionRejects": cgkLZoneStatsOriginAdmissionRejects,
       "cgkLZoneStatsOriginTotalConcurrentCalls": cgkLZoneStatsOriginTotalConcurrentCalls,
       "cgkLocalZoneStatsLocationTable": cgkLocalZoneStatsLocationTable,
       "cgkLocalZoneStatsLocationTableEntry": cgkLocalZoneStatsLocationTableEntry,
       "cgkLZoneStatsSentLocationRequests": cgkLZoneStatsSentLocationRequests,
       "cgkLZoneStatsRcvdLocationConfirms": cgkLZoneStatsRcvdLocationConfirms,
       "cgkLZoneStatsSentLocationConfirms": cgkLZoneStatsSentLocationConfirms,
       "cgkLZoneStatsRcvdLocationRejects": cgkLZoneStatsRcvdLocationRejects,
       "cgkLZoneStatsSentLocationRejects": cgkLZoneStatsSentLocationRejects,
       "cgkLocalZoneStatsRegistrationTable": cgkLocalZoneStatsRegistrationTable,
       "cgkLocalZoneStatsRegistrationTableEntry": cgkLocalZoneStatsRegistrationTableEntry,
       "cgkLZoneStatsFullRegistrationRequests": cgkLZoneStatsFullRegistrationRequests,
       "cgkLZoneStatsLightRegistrationRequests": cgkLZoneStatsLightRegistrationRequests,
       "cgkLZoneStatsRegistrationConfirms": cgkLZoneStatsRegistrationConfirms,
       "cgkLZoneStatsRegistrationRejects": cgkLZoneStatsRegistrationRejects,
       "cgkLZoneStatsRegisteredEndpoints": cgkLZoneStatsRegisteredEndpoints,
       "cgkLocalZoneStatsUnRegistrationTable": cgkLocalZoneStatsUnRegistrationTable,
       "cgkLocalZoneStatsUnRegistrationTableEntry": cgkLocalZoneStatsUnRegistrationTableEntry,
       "cgkLZoneStatsRcvdUnregistrationRequests": cgkLZoneStatsRcvdUnregistrationRequests,
       "cgkLZoneStatsSentUnregistrationRequests": cgkLZoneStatsSentUnregistrationRequests,
       "cgkLZoneStatsTimeoutSentUnregistrationRequests": cgkLZoneStatsTimeoutSentUnregistrationRequests,
       "cgkLZoneStatsRcvdUnregistrationConfirms": cgkLZoneStatsRcvdUnregistrationConfirms,
       "cgkLZoneStatsSentUnregistrationConfirms": cgkLZoneStatsSentUnregistrationConfirms,
       "cgkLZoneStatsRcvdUnregistrationRejects": cgkLZoneStatsRcvdUnregistrationRejects,
       "cgkLZoneStatsSentUnregistrationRejects": cgkLZoneStatsSentUnregistrationRejects,
       "cgkLocalZoneStatsDisengageTable": cgkLocalZoneStatsDisengageTable,
       "cgkLocalZoneStatsDisengageTableEntry": cgkLocalZoneStatsDisengageTableEntry,
       "cgkLZoneStatsRcvdDisengageRequests": cgkLZoneStatsRcvdDisengageRequests,
       "cgkLZoneStatsSentDisengageRequests": cgkLZoneStatsSentDisengageRequests,
       "cgkLZoneStatsRcvdDisengageConfirms": cgkLZoneStatsRcvdDisengageConfirms,
       "cgkLZoneStatsSentDisengageConfirms": cgkLZoneStatsSentDisengageConfirms,
       "cgkLZoneStatsRcvdDisengageRejects": cgkLZoneStatsRcvdDisengageRejects,
       "cgkLZoneStatsSentDisengageRejects": cgkLZoneStatsSentDisengageRejects,
       "cgkRemoteZone": cgkRemoteZone,
       "cgkRZoneTotalBandwidth": cgkRZoneTotalBandwidth,
       "cgkRZoneAllocTotalBandwidth": cgkRZoneAllocTotalBandwidth,
       "cgkHistory": cgkHistory,
       "cgkHistoryMaxEventEntries": cgkHistoryMaxEventEntries,
       "cgkHistoryEventTable": cgkHistoryEventTable,
       "cgkHistoryEventEntry": cgkHistoryEventEntry,
       "cgkHistoryEventIndex": cgkHistoryEventIndex,
       "cgkHistoryEventType": cgkHistoryEventType,
       "cgkHistoryEventTime": cgkHistoryEventTime,
       "cgkHistoryEventText": cgkHistoryEventText,
       "cgkHistoryEventEndpointType": cgkHistoryEventEndpointType,
       "cgkHistoryEventEndpointAddrTag": cgkHistoryEventEndpointAddrTag,
       "cgkHistoryEventEndpointAddress": cgkHistoryEventEndpointAddress,
       "cgkHistoryEventEndpointH323id": cgkHistoryEventEndpointH323id,
       "cgkGeneralConfig": cgkGeneralConfig,
       "cgkMIBEnableEventNotification": cgkMIBEnableEventNotification,
       "cgkMIBDefaultTotalBandwidth": cgkMIBDefaultTotalBandwidth,
       "cgkMIBDefaultInterzoneBandwidth": cgkMIBDefaultInterzoneBandwidth,
       "cgkMIBDefaultSessionBandwidth": cgkMIBDefaultSessionBandwidth,
       "cgkGeneralStats": cgkGeneralStats,
       "cgkStatsAdmissionRequests": cgkStatsAdmissionRequests,
       "cgkStatsOriginAdmissionRequests": cgkStatsOriginAdmissionRequests,
       "cgkStatsAdmissionConfirms": cgkStatsAdmissionConfirms,
       "cgkStatsOriginAdmissionConfirms": cgkStatsOriginAdmissionConfirms,
       "cgkStatsAdmissionRejects": cgkStatsAdmissionRejects,
       "cgkStatsOriginAdmissionRejects": cgkStatsOriginAdmissionRejects,
       "cgkStatsTotalConcurrentCalls": cgkStatsTotalConcurrentCalls,
       "cgkStatsOriginTotalConcurrentCalls": cgkStatsOriginTotalConcurrentCalls,
       "cgkStatsRcvdLocationRequests": cgkStatsRcvdLocationRequests,
       "cgkStatsSentLocationRequests": cgkStatsSentLocationRequests,
       "cgkStatsRcvdLocationConfirms": cgkStatsRcvdLocationConfirms,
       "cgkStatsSentLocationConfirms": cgkStatsSentLocationConfirms,
       "cgkStatsRcvdLocationRejects": cgkStatsRcvdLocationRejects,
       "cgkStatsSentLocationRejects": cgkStatsSentLocationRejects,
       "cgkStatsRegisteredEndpoints": cgkStatsRegisteredEndpoints,
       "cgkStatsRcvdDisengageRequests": cgkStatsRcvdDisengageRequests,
       "cgkStatsSentDisengageRequests": cgkStatsSentDisengageRequests,
       "cgkStatsRcvdDisengageConfirms": cgkStatsRcvdDisengageConfirms,
       "cgkStatsSentDisengageConfirms": cgkStatsSentDisengageConfirms,
       "cgkStatsRcvdDisengageRejects": cgkStatsRcvdDisengageRejects,
       "cgkStatsSentDisengageRejects": cgkStatsSentDisengageRejects,
       "ciscoGatekeeperMIBNotificationPrefix": ciscoGatekeeperMIBNotificationPrefix,
       "ciscoGatekeeperMIBNotifications": ciscoGatekeeperMIBNotifications,
       "ciscoGatekeeperEvent": ciscoGatekeeperEvent,
       "ciscoGatekeeperMIBConformance": ciscoGatekeeperMIBConformance,
       "ciscoGatekeeperMIBCompliance": ciscoGatekeeperMIBCompliance,
       "cgkGatekeeperCompliance": cgkGatekeeperCompliance,
       "cgkGatekeeperComplianceRev1": cgkGatekeeperComplianceRev1,
       "cgkGatekeeperComplianceRev2": cgkGatekeeperComplianceRev2,
       "cgkGatekeeperComplianceRev3": cgkGatekeeperComplianceRev3,
       "cgkGatekeeperComplianceRev4": cgkGatekeeperComplianceRev4,
       "ciscoGatekeeperMIBGroups": ciscoGatekeeperMIBGroups,
       "cgkZoneGroup": cgkZoneGroup,
       "cgkZoneSubnetGroup": cgkZoneSubnetGroup,
       "cgkLocalZoneGroup": cgkLocalZoneGroup,
       "cgkHistoryEventGroup": cgkHistoryEventGroup,
       "cgkGeneralGroup": cgkGeneralGroup,
       "cgkNotificationsGroup": cgkNotificationsGroup,
       "cgkLocalZoneGroupRev1": cgkLocalZoneGroupRev1,
       "cgkLocalZoneGroupRev2": cgkLocalZoneGroupRev2,
       "cgkZoneMgmtStatsGroup": cgkZoneMgmtStatsGroup,
       "cgkGeneralMgmtStatsGroup": cgkGeneralMgmtStatsGroup,
       "cgkRemoteZoneGroup": cgkRemoteZoneGroup}
)
