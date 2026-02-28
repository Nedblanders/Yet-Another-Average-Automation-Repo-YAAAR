# SNMP MIB module (CISCO-WAN-ATM-CUG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-CUG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:24 2026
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

(AtmAddr,) = mibBuilder.importSymbols(
    "ATM-TC-MIB",
    "AtmAddr")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanAtmCugMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999)
)
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIB.setRevisions(
        ("2002-03-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIB.setLastUpdated("200203220000Z")
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIB.setDescription("This MIB module is intended for the management of 'Closed User Group(CUG)' in Cisco ATM switches. This MIB definition is based upon 'Closed User Group' recommended by International Telecommunication Union(ITU). The CUG supplementary service enables users to form groups, to and from which access is restricted. A specific user may be member of one or more closed user groups. Members of a specific closed user group can communicate among themselves but not, in general, with users outside the group. Specific CUG members can have additional capabilities that allow them to originate calls to destinations outside the group, and/or to receive calls from outside the group. Specific CUG members can have additional restrictions that prevent them from originating calls to other members of the CUG, or from receiving calls from other members of the CUG. ITU-T Q.2955.1 Stage 3 description for community of interest supplementary services using B-ISDN Digital Subscriber Signalling System No.2(DSS 2): Closed User Group(CUG).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoAtmAddressType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(3,
              8)
        )
    )
    namedValues = NamedValues(
        *(("e164", 3),
          ("nsap", 8))
    )

    if mibBuilder.loadTexts:
        description = "The type of an ATM Address. The value e164(3) indicates the address format is that of ITU-T defined address format. The value nsap(8) indicates the address format is that of ATM private network address or ATM end-point identifiers. The CiscoAtmAddressType textual convention SHOULD NOT be subtyped in object type definitions to support future extensions. It MAY be subtyped in compliance statements in order to require only a subset of these address types for a compliant implementation. Note that the enumerated values of this TC are aligned with AddressFamilyNumbers from IANA-ADDRESS-FAMILY-NUMBERS-MIB."


class CiscoAtmAddressLength(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 160),
    )

    if mibBuilder.loadTexts:
        description = "The length (in bits) of an ATM Address."


class CiscoAtmInterlockCode(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(24, 24),
    )
    fixed_length = 24

    if mibBuilder.loadTexts:
        description = "A Closed User Group(CUG) Interlock Code. Each 'Interlock Code' uniquely identifies a Closed User Group in the network. This is a 'PNNI Interlock Code', it contains a 20-octet ATM End Station Address(AESA) and a 4-octet Suffix. "
    if mibBuilder.loadTexts:
        reference = "ATM Forum, Closed User Group, Section 3"


# MIB Managed Objects in the order of their OIDs

_CwaCugMIBNotifications_ObjectIdentity = ObjectIdentity
cwaCugMIBNotifications = _CwaCugMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 0)
)
_CwaCugMIBObjects_ObjectIdentity = ObjectIdentity
cwaCugMIBObjects = _CwaCugMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1)
)
_CwaCug_ObjectIdentity = ObjectIdentity
cwaCug = _CwaCug_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1)
)
_CwaCugTable_Object = MibTable
cwaCugTable = _CwaCugTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwaCugTable.setStatus("current")
if mibBuilder.loadTexts:
    cwaCugTable.setDescription("This table contains a sequence of CUGs for each ATM address.")
_CwaCugEntry_Object = MibTableRow
cwaCugEntry = _CwaCugEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1)
)
cwaCugEntry.setIndexNames(
    (0, "CISCO-WAN-ATM-CUG-MIB", "cwaAtmAddress"),
    (0, "CISCO-WAN-ATM-CUG-MIB", "cwaAddressLength"),
    (0, "CISCO-WAN-ATM-CUG-MIB", "cwaCugIndex"),
)
if mibBuilder.loadTexts:
    cwaCugEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwaCugEntry.setDescription("The entry represents one CUG for an ATM address.")
_CwaAtmAddress_Type = AtmAddr
_CwaAtmAddress_Object = MibTableColumn
cwaAtmAddress = _CwaAtmAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 1),
    _CwaAtmAddress_Type()
)
cwaAtmAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaAtmAddress.setStatus("current")
if mibBuilder.loadTexts:
    cwaAtmAddress.setDescription("A provisioned ATM address on the managed system.")
_CwaAddressLength_Type = CiscoAtmAddressLength
_CwaAddressLength_Object = MibTableColumn
cwaAddressLength = _CwaAddressLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 2),
    _CwaAddressLength_Type()
)
cwaAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    cwaAddressLength.setDescription("This is the length (in bits) of the 'cwtAtmAddress'. ")


class _CwaCugIndex_Type(Integer32):
    """Custom type cwaCugIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CwaCugIndex_Type.__name__ = "Integer32"
_CwaCugIndex_Object = MibTableColumn
cwaCugIndex = _CwaCugIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 3),
    _CwaCugIndex_Type()
)
cwaCugIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaCugIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwaCugIndex.setReference("ITU-T Specification Q.2955.1 section 1.3.3")
if mibBuilder.loadTexts:
    cwaCugIndex.setDescription("The CUG index is a parameter used by the calling user to select a particular CUG when originating a call. The index is also used by the network to indicate to the called user the CUG from which an incoming call has originated. This index has only local significance. Each 'cwaCugIndex' assigned to an ATM address must be unique for this ATM address. For each 'cwaCugIndex' must have one corresponding cwaInterLockCode assigned.")
_CwaAddressPlan_Type = CiscoAtmAddressType
_CwaAddressPlan_Object = MibTableColumn
cwaAddressPlan = _CwaAddressPlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 4),
    _CwaAddressPlan_Type()
)
cwaAddressPlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaAddressPlan.setStatus("current")
if mibBuilder.loadTexts:
    cwaAddressPlan.setDescription("This is the type of the ATM address associated with this entry.")
_CwaInterlockCode_Type = CiscoAtmInterlockCode
_CwaInterlockCode_Object = MibTableColumn
cwaInterlockCode = _CwaInterlockCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 5),
    _CwaInterlockCode_Type()
)
cwaInterlockCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaInterlockCode.setStatus("current")
if mibBuilder.loadTexts:
    cwaInterlockCode.setReference("ATM Forum, Closed User Group, Section 3")
if mibBuilder.loadTexts:
    cwaInterlockCode.setDescription("This is the 'Closed User Group(CUG) Interlock Code' associated with this entry.")


class _CwaCallsBarred_Type(Integer32):
    """Custom type cwaCallsBarred based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("incoming", 2),
          ("outgoing", 3))
    )


_CwaCallsBarred_Type.__name__ = "Integer32"
_CwaCallsBarred_Object = MibTableColumn
cwaCallsBarred = _CwaCallsBarred_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 6),
    _CwaCallsBarred_Type()
)
cwaCallsBarred.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaCallsBarred.setStatus("current")
if mibBuilder.loadTexts:
    cwaCallsBarred.setReference("ITU-T Specification Q.2955.1 Sections 1.3.9 and 1.3.13")
if mibBuilder.loadTexts:
    cwaCallsBarred.setDescription("This variable indicates if this member can receive calls from or make calls to other members of the same CUG. When this variable is set to none(1), it means this CUG member can receive calls from and make calls to other members in the same CUG. When this variable is set to incoming(2), it means this member cannot receive incoming calls from other members in the same CUG. When this variable is set to outgoing(3), it means this member cannot make calls to other members in the same CUG. ")
_CwaCugRowStatus_Type = RowStatus
_CwaCugRowStatus_Object = MibTableColumn
cwaCugRowStatus = _CwaCugRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 1, 1, 1, 7),
    _CwaCugRowStatus_Type()
)
cwaCugRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaCugRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwaCugRowStatus.setDescription("The row status of each entry in this table. Once the 'cwaInterlockCode' is created, it cannot be modified. If the management station wants to assign a different Interlock Code to the same 'cwaCugIndex', the management station must remove the current entry and then add a new entry with the same 'cwaCugIndex' and a different 'cwaInterlockCode.")
_CwaAddressCug_ObjectIdentity = ObjectIdentity
cwaAddressCug = _CwaAddressCug_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2)
)
_CwaAddressCugTable_Object = MibTable
cwaAddressCugTable = _CwaAddressCugTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwaAddressCugTable.setStatus("current")
if mibBuilder.loadTexts:
    cwaAddressCugTable.setReference("ITU-T Specification Q.2955.1 Section 1.3")
if mibBuilder.loadTexts:
    cwaAddressCugTable.setDescription("A table of CUG parameters associated with each provisioned ATM address.")
_CwaAddressCugEntry_Object = MibTableRow
cwaAddressCugEntry = _CwaAddressCugEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2, 1, 1)
)
cwaAddressCugEntry.setIndexNames(
    (0, "CISCO-WAN-ATM-CUG-MIB", "cwaAtmAddress"),
    (0, "CISCO-WAN-ATM-CUG-MIB", "cwaAddressLength"),
)
if mibBuilder.loadTexts:
    cwaAddressCugEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwaAddressCugEntry.setDescription("The managed system will automatically create an entry in this table when the first CUG is created for the same ATM address in 'cwaCugTable'. A entry in this table is automatically destroyed by the managed system when all CUGs of the same ATM address are destroyed in the 'cwaCugTable'.")
_CwaCugAtmAddressPlan_Type = CiscoAtmAddressType
_CwaCugAtmAddressPlan_Object = MibTableColumn
cwaCugAtmAddressPlan = _CwaCugAtmAddressPlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2, 1, 1, 1),
    _CwaCugAtmAddressPlan_Type()
)
cwaCugAtmAddressPlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaCugAtmAddressPlan.setStatus("current")
if mibBuilder.loadTexts:
    cwaCugAtmAddressPlan.setDescription("This is the type of the ATM address associated with this entry.")


class _CwaIncomingAccess_Type(Integer32):
    """Custom type cwaIncomingAccess based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notAllowed", 1),
          ("allowed", 2))
    )


_CwaIncomingAccess_Type.__name__ = "Integer32"
_CwaIncomingAccess_Object = MibTableColumn
cwaIncomingAccess = _CwaIncomingAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2, 1, 1, 2),
    _CwaIncomingAccess_Type()
)
cwaIncomingAccess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaIncomingAccess.setStatus("current")
if mibBuilder.loadTexts:
    cwaIncomingAccess.setReference("ITU-T Specification Q.2955.1 section 1.3.8")
if mibBuilder.loadTexts:
    cwaIncomingAccess.setDescription("This variable decides whether 'incoming access' is allowed for a CUG user. the 'incoming access' allows a CUG user to receive calls from all other non-CUG users and also from those other CUG user that allow 'outgoing access'. When the value is set to notAllowed(1), the 'incoming access' is not allowed. When the value is set to allowed(2), the 'incoming access' is allowed. When this entry is created, this variable has a value of notAllowed(1).")


class _CwaOutgoingAccess_Type(Integer32):
    """Custom type cwaOutgoingAccess based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notAllowed", 1),
          ("allowedPerCall", 2),
          ("allowedPermanently", 3))
    )


_CwaOutgoingAccess_Type.__name__ = "Integer32"
_CwaOutgoingAccess_Object = MibTableColumn
cwaOutgoingAccess = _CwaOutgoingAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2, 1, 1, 3),
    _CwaOutgoingAccess_Type()
)
cwaOutgoingAccess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaOutgoingAccess.setStatus("current")
if mibBuilder.loadTexts:
    cwaOutgoingAccess.setReference("ITU-T Specification Q.2955.1 section 1.3.9")
if mibBuilder.loadTexts:
    cwaOutgoingAccess.setDescription("This variable decides whether 'outgoing access' is allowed for a CUG user. The 'outgoing access' allows a member of a CUG to make calls to other non-CUG members and also to those other CUG members that allow 'incoming access'. When the value is set to notAllowed(1), the 'outgoinging access' is not allowed. When the value is set to allowedPerCall(2), the 'outgoing access' is granted on a per call basis. This means for each call, the 'outgoing access' request must be part of the call SETUP message. When the value is set to allowedPermanently(3), the 'outgoing access' is allowed for all calls. When this entry is created by the managed system, this variable has a value of notAllowed(1).")


class _CwaPreferentialCug_Type(Integer32):
    """Custom type cwaPreferentialCug based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwaPreferentialCug_Type.__name__ = "Integer32"
_CwaPreferentialCug_Object = MibTableColumn
cwaPreferentialCug = _CwaPreferentialCug_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 1, 2, 1, 1, 4),
    _CwaPreferentialCug_Type()
)
cwaPreferentialCug.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwaPreferentialCug.setStatus("current")
if mibBuilder.loadTexts:
    cwaPreferentialCug.setReference("ITU-T Specification Q.2955.1 section 1.3.14")
if mibBuilder.loadTexts:
    cwaPreferentialCug.setDescription("The CUG index of the 'preferential CUG' for this address. There can be only one 'preferential CUG' for an address. A CUG user subscribing to 'preferential CUG' nominates a CUG index which the network uses as a default to identify the required CUG in the absence of any CUG information in the outgoing call request. A value of zero means the address does not have a preferential CUG. The value of this variable must correspond to a 'cwaCugIndex' of an entry in the 'cwaCugTable'. When an entry is created by the managed system, this variable has a value of 0. When selecting a 'preferential' CUG in the address's CUGs, the corresponding CUG must allow outgoing calls. This means 'cwaCallsBarred'(Outgoing Calls Barred) must not have a value of outgoing(2) for the corresponding CUG.")
_CiscoWanAtmCugMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanAtmCugMIBConformance = _CiscoWanAtmCugMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 3)
)
_CiscoWanAtmCugMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanAtmCugMIBCompliances = _CiscoWanAtmCugMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 3, 1)
)
_CiscoWanAtmCugMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanAtmCugMIBGroups = _CiscoWanAtmCugMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 3, 2)
)

# Managed Objects groups

ciscoWanAtmCugGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 3, 2, 1)
)
ciscoWanAtmCugGroup.setObjects(
      *(("CISCO-WAN-ATM-CUG-MIB", "cwaAddressPlan"),
        ("CISCO-WAN-ATM-CUG-MIB", "cwaInterlockCode"),
        ("CISCO-WAN-ATM-CUG-MIB", "cwaCallsBarred"),
        ("CISCO-WAN-ATM-CUG-MIB", "cwaCugRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmCugGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmCugGroup.setDescription("This group contains the CUGs for each ATM address on the managed system.")

ciscoWanAtmAddressCugGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 3, 2, 2)
)
ciscoWanAtmAddressCugGroup.setObjects(
      *(("CISCO-WAN-ATM-CUG-MIB", "cwaCugAtmAddressPlan"),
        ("CISCO-WAN-ATM-CUG-MIB", "cwaIncomingAccess"),
        ("CISCO-WAN-ATM-CUG-MIB", "cwaOutgoingAccess"),
        ("CISCO-WAN-ATM-CUG-MIB", "cwaPreferentialCug"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmAddressCugGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmAddressCugGroup.setDescription("This group contains objects for the CUG for each ATM address on the managed system.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanAtmCugMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 99999, 3, 1, 1)
)
ciscoWanAtmCugMIBCompliance.setObjects(
      *(("CISCO-WAN-ATM-CUG-MIB", "ciscoWanAtmCugGroup"),
        ("CISCO-WAN-ATM-CUG-MIB", "ciscoWanAtmAddressCugGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmCugMIBCompliance.setDescription("The compliance statement for SNMPv2 entities which implement Closed User Groups(CUG).")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-CUG-MIB",
    **{"CiscoAtmAddressType": CiscoAtmAddressType,
       "CiscoAtmAddressLength": CiscoAtmAddressLength,
       "CiscoAtmInterlockCode": CiscoAtmInterlockCode,
       "ciscoWanAtmCugMIB": ciscoWanAtmCugMIB,
       "cwaCugMIBNotifications": cwaCugMIBNotifications,
       "cwaCugMIBObjects": cwaCugMIBObjects,
       "cwaCug": cwaCug,
       "cwaCugTable": cwaCugTable,
       "cwaCugEntry": cwaCugEntry,
       "cwaAtmAddress": cwaAtmAddress,
       "cwaAddressLength": cwaAddressLength,
       "cwaCugIndex": cwaCugIndex,
       "cwaAddressPlan": cwaAddressPlan,
       "cwaInterlockCode": cwaInterlockCode,
       "cwaCallsBarred": cwaCallsBarred,
       "cwaCugRowStatus": cwaCugRowStatus,
       "cwaAddressCug": cwaAddressCug,
       "cwaAddressCugTable": cwaAddressCugTable,
       "cwaAddressCugEntry": cwaAddressCugEntry,
       "cwaCugAtmAddressPlan": cwaCugAtmAddressPlan,
       "cwaIncomingAccess": cwaIncomingAccess,
       "cwaOutgoingAccess": cwaOutgoingAccess,
       "cwaPreferentialCug": cwaPreferentialCug,
       "ciscoWanAtmCugMIBConformance": ciscoWanAtmCugMIBConformance,
       "ciscoWanAtmCugMIBCompliances": ciscoWanAtmCugMIBCompliances,
       "ciscoWanAtmCugMIBCompliance": ciscoWanAtmCugMIBCompliance,
       "ciscoWanAtmCugMIBGroups": ciscoWanAtmCugMIBGroups,
       "ciscoWanAtmCugGroup": ciscoWanAtmCugGroup,
       "ciscoWanAtmAddressCugGroup": ciscoWanAtmAddressCugGroup}
)
