# SNMP MIB module (CISCO-ITP-ACL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-ACL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:09 2026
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

(CItpTcAclId,
 CItpTcEncodingSchemeValue,
 CItpTcGlobalTitleSelector,
 CItpTcNAI,
 CItpTcNumberingPlan,
 CItpTcPointCode,
 CItpTcPointCodeMask,
 CItpTcServiceIndicator,
 CItpTcSubSystemNumber,
 CItpTcSubSystemNumberMask,
 CItpTcTranslationType) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcAclId",
    "CItpTcEncodingSchemeValue",
    "CItpTcGlobalTitleSelector",
    "CItpTcNAI",
    "CItpTcNumberingPlan",
    "CItpTcPointCode",
    "CItpTcPointCodeMask",
    "CItpTcServiceIndicator",
    "CItpTcSubSystemNumber",
    "CItpTcSubSystemNumberMask",
    "CItpTcTranslationType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoItpAclMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227)
)
if mibBuilder.loadTexts:
    ciscoItpAclMIB.setRevisions(
        ("2001-08-29 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoItpAclMIB.setLastUpdated("200108290000Z")
if mibBuilder.loadTexts:
    ciscoItpAclMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpAclMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpAclMIB.setDescription("The MIB for managing access lists that control messages transported over Signalling System No. 7 (SS7) Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signaling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CItpAclAction(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("accept", 1),
          ("discard", 2))
    )

    if mibBuilder.loadTexts:
        description = "The list of possible actions to be performed on a packet when information in message matches an access control entry . 'accept' : The matching packet is accepted for further processing. 'discard' : The matching packet is to be discarded without any further processing on this packet."


# MIB Managed Objects in the order of their OIDs

_CItpAclMIBNotifs_ObjectIdentity = ObjectIdentity
cItpAclMIBNotifs = _CItpAclMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 0)
)
_CItpAclMIBObjects_ObjectIdentity = ObjectIdentity
cItpAclMIBObjects = _CItpAclMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1)
)
_CItpAclScalars_ObjectIdentity = ObjectIdentity
cItpAclScalars = _CItpAclScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 1)
)
_CItpAclConfigLastChanged_Type = TimeStamp
_CItpAclConfigLastChanged_Object = MibScalar
cItpAclConfigLastChanged = _CItpAclConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 1, 1),
    _CItpAclConfigLastChanged_Type()
)
cItpAclConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpAclConfigLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpAclTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the cItpAclTable.")
_CItpAclConfig_ObjectIdentity = ObjectIdentity
cItpAclConfig = _CItpAclConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2)
)
_CItpAclTable_Object = MibTable
cItpAclTable = _CItpAclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cItpAclTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclTable.setDescription("A table of SP access controls. The access control definition controls which packets are accepted or rejected. The access control may be applied before sending the packet to the routing table or may be applied after the packet is processed by the routing table. Entries are added to this table via cItpAclRowStatus in accordance with the RowStatus convention.")
_CItpAclTableEntry_Object = MibTableRow
cItpAclTableEntry = _CItpAclTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1)
)
cItpAclTableEntry.setIndexNames(
    (0, "CISCO-ITP-ACL-MIB", "cItpAclId"),
    (0, "CISCO-ITP-ACL-MIB", "cItpAclEntryType"),
    (0, "CISCO-ITP-ACL-MIB", "cItpAclEntryNumber"),
)
if mibBuilder.loadTexts:
    cItpAclTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclTableEntry.setDescription("A list of Signalling Point access control attributes.")
_CItpAclId_Type = CItpTcAclId
_CItpAclId_Object = MibTableColumn
cItpAclId = _CItpAclId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 1),
    _CItpAclId_Type()
)
cItpAclId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpAclId.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclId.setDescription("The identifier used to select a list of access list entries. The administrator will select an valid identifier within the specified range defined for SS7 access lists.")


class _CItpAclEntryType_Type(Integer32):
    """Custom type cItpAclEntryType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("comment", 1),
          ("entry", 2))
    )


_CItpAclEntryType_Type.__name__ = "Integer32"
_CItpAclEntryType_Object = MibTableColumn
cItpAclEntryType = _CItpAclEntryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 2),
    _CItpAclEntryType_Type()
)
cItpAclEntryType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpAclEntryType.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclEntryType.setDescription("The list of possible entry types. 'comments' : A statement used to describe and document access list entries. 'entry' : A access list entry.")


class _CItpAclEntryNumber_Type(Unsigned32):
    """Custom type cItpAclEntryNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CItpAclEntryNumber_Type.__name__ = "Unsigned32"
_CItpAclEntryNumber_Object = MibTableColumn
cItpAclEntryNumber = _CItpAclEntryNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 3),
    _CItpAclEntryNumber_Type()
)
cItpAclEntryNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpAclEntryNumber.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclEntryNumber.setDescription("An numeric value assigned to each access list entry. The entries of the same type must be unique. Entries will be tested in ascending order.")


class _CItpAclAction_Type(CItpAclAction):
    """Custom type cItpAclAction based on CItpAclAction"""
    defaultValue = 1


_CItpAclAction_Type.__name__ = "CItpAclAction"
_CItpAclAction_Object = MibTableColumn
cItpAclAction = _CItpAclAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 4),
    _CItpAclAction_Type()
)
cItpAclAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclAction.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclAction.setDescription("The action to be performed on the packet that matched this access control.")


class _CItpAclParameters_Type(Bits):
    """Custom type cItpAclParameters based on Bits"""
    namedValues = NamedValues(
        *(("si", 0),
          ("dpc", 1),
          ("dpcMask", 2),
          ("opc", 3),
          ("opcMask", 4),
          ("pattern", 5),
          ("comment", 6),
          ("cgpa", 7),
          ("cgpaMask", 8),
          ("cdpa", 9),
          ("cdpaMask", 10),
          ("selector", 11),
          ("aft", 12),
          ("aftMask", 13),
          ("all", 14))
    )

_CItpAclParameters_Type.__name__ = "Bits"
_CItpAclParameters_Object = MibTableColumn
cItpAclParameters = _CItpAclParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 5),
    _CItpAclParameters_Type()
)
cItpAclParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclParameters.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclParameters.setDescription("The cItpAclType object indicates which types of tests will be processed on the each access list entry. Each may contain one or more filters. The filter will be processed ascending order(si,dpc...all). Each test is evaluated and if true the packet is processed according to cItpAclAction. 'si' : The cItpAclSi is the relevant column. The packet is compared to cItpAclSi to determine if the packet matches this filter. 'dpc' : The cItpAclDpc and cItpAclDpcMask are the relevant columns. The packet is compared to cItpAclDpc in conjunction with cItpAclDpcMask to determine if the packet matches this access control. The mask is first negated (~mask) and bitwise AND is perform with mask and dpc. 'dpcMask' : Indicates that a mask is to be applied when the dpc filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'opc' : cItpAclOpc and cItpAclOpcMask are the relevant columns. The packet is compared to cItpAclOpc in conjunction with cItpAclOpcMask to determine if the packet matches this access control. The mask is first negated (~mask) and bitwise AND is perform with mask and opc. 'opcMask' : Indicates that a mask is to be applied when the opc filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'pattern' : cItpAclPattern and cItpAclOffset are the relevant columns. The matching criteria is based on matching the pattern specified by cItpAclPattern at offset cItpAclOffset from the start of the packet. 'comment' : The cItpAclComment object provides an entry that can be used to describe filters. 'cgpa' : The cItpAclCgpa, cItpAclCgpaMask, cItpAclCgpaSsn and cItpAclCgpaSsnMask are the relevant columns. The Calling Party Point code is compare with cItpAclCgpaPC using the ItpAclCgpaMask. Also, the cItpAclCgpaSsn and cItpAclCgpaSsnMask are compared if specified. 'cgpaMask': Indicates that a mask is to be applied when the cgpa filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'cgpaSsn' : Indicates that a Subsystem Number(SSN) is to be checked when the cgpa filter is specified. 'cgpaSsnMask': Indicates that SSN mask is to be applied when checking the SSN number for the cgpa filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'cdpa' : The cItpAclCdpa, cItpAclCdpaMask, cItpAclCdpaSsn and cItpAclCdpaSsnMask are the relevant columns. The Called Party Point code is compared with cItpAclCcpa using the ItpAclCcpaMask. Also, the cItpAclCcpaSsn and cItpAclCcpaSsnMask are compared if specified. 'cdpaMask': Indicates that a mask is to be applied when the cdpa filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'cdpaSsn' : Indicates that a SSN is to be checked when the cdpa filter is specified. 'cdpaSsnMask': Indicates that SSN mask is to be applied when checking the SSN number for the cdpa filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'selector': The Global Title Selector is used to select which objects will be tested and in what order the tests will be applied as follows. x The types of translations are different based on the variant. In both, variants the translation type and other parameters are used to provide the following types of translations. - Intermediate GTT resulting in MSUs routed to a solitary point code - Intermediate GTT resulting in MSUs load balanced across two or more point codes - Final GTT routed to a solitary point code - Final GTT routed to a primary and backup point-code and SSN (dominant mode) - Final GTT load balanced across a group of point-codes and subsystems For ANSI the translation types are defined in TABLE B.1/T1.112.3 of TR-NWT-000246. The ANSI selector table may be a simple flat table/array of 256 Translation Types(0-255). In this method of translation tables can be directly accessed using the translation type from the Called Party Point Code. For ITU section 2.4.5 of ITU-T Q.714, defines the use of the Global Tile Indicator(GTI), along with Translation Type(TT), Network Plan(NP), and Nature of Address Indicator(NAI), as selectors for the table to perform the Global Title Translation(GTT). In this cae the selector table must be searched using a combination oF GTI, TT, NP and NAI. The objects cItpAclGtiSelector, cItpAclGtiTranslateType, cItpAclGtiNumberingPlan, cItpAclGtiNai, and cItpAclGtiEsv are the relevant columns. These object will be used in the following order based on variant and translation type. 1 => cItpAclGtiNai 2 => cItpAclGtiTranslateType 3 => cItpAclGtiTranslateType cItpAclGtiNumberingPlan cItpAclGtiEsv 4 => cItpAclGtiTranslateType cItpAclGtiNumberingPlan cItpAclGtiNai cItpAclGtiEsv 'aft' : The cItpAclAft, cItpAclAftMask, cItpAclAftSsn and cItpAclAftSsnMask are the relevant columns. The affected point code is compared with cItpAclAftPC using the ItpAclAftMask. Also, the cItpAclAftSsn and cItpAclAftSsnMask are compared if specified. 'aftMask': Indicates that a mask is to be applied when the aft filter is specified. If the mask is not specified then the mask is assumed to be all zeros. 'all' : Used in conjunction with cItpAclAction to specify defaults for packet that did not match any specified access list entry.")
_CItpAclDpc_Type = CItpTcPointCode
_CItpAclDpc_Object = MibTableColumn
cItpAclDpc = _CItpAclDpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 6),
    _CItpAclDpc_Type()
)
cItpAclDpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclDpc.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclDpc.setDescription("The destination point code specified for this ACL. The 'dpc' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclDpcMask_Type = CItpTcPointCodeMask
_CItpAclDpcMask_Object = MibTableColumn
cItpAclDpcMask = _CItpAclDpcMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 7),
    _CItpAclDpcMask_Type()
)
cItpAclDpcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclDpcMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclDpcMask.setDescription("The mask used to define which part of the point code in the packet is significant when comparing the destination point code with cItpAclDpc. The 'dpcMask' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclOpc_Type = CItpTcPointCode
_CItpAclOpc_Object = MibTableColumn
cItpAclOpc = _CItpAclOpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 8),
    _CItpAclOpc_Type()
)
cItpAclOpc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclOpc.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclOpc.setDescription("The origin point code specified in this ACL. The 'opc' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclOpcMask_Type = CItpTcPointCodeMask
_CItpAclOpcMask_Object = MibTableColumn
cItpAclOpcMask = _CItpAclOpcMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 9),
    _CItpAclOpcMask_Type()
)
cItpAclOpcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclOpcMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclOpcMask.setDescription("The mask used to define which part of the origin point code in the packet is significant when comparing the origin point code with cItpAclDpc. The 'opcMask' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclSi_Type = CItpTcServiceIndicator
_CItpAclSi_Object = MibTableColumn
cItpAclSi = _CItpAclSi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 10),
    _CItpAclSi_Type()
)
cItpAclSi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclSi.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclSi.setDescription("The Service Indicator Octet. The 'si' bit in the cItpAclParameters object is used indicate whether this object has been specified.")


class _CItpAclPattern_Type(SnmpAdminString):
    """Custom type cItpAclPattern based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CItpAclPattern_Type.__name__ = "SnmpAdminString"
_CItpAclPattern_Object = MibTableColumn
cItpAclPattern = _CItpAclPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 11),
    _CItpAclPattern_Type()
)
cItpAclPattern.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclPattern.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclPattern.setDescription("The pattern used to match a packet at offset cItpAclOffset. The 'pattern' bit in the cItpAclParameters object is used indicate whether this object has been specified.")


class _CItpAclOffset_Type(Unsigned32):
    """Custom type cItpAclOffset based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CItpAclOffset_Type.__name__ = "Unsigned32"
_CItpAclOffset_Object = MibTableColumn
cItpAclOffset = _CItpAclOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 12),
    _CItpAclOffset_Type()
)
cItpAclOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclOffset.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclOffset.setDescription("The offset into the packet were we begin matching the pattern specified by cItpAclPattern is to start. The 'pattern' bit in the cItpAclParameters object is used indicate whether this object has been specified.")


class _CItpAclComment_Type(SnmpAdminString):
    """Custom type cItpAclComment based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )


_CItpAclComment_Type.__name__ = "SnmpAdminString"
_CItpAclComment_Object = MibTableColumn
cItpAclComment = _CItpAclComment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 13),
    _CItpAclComment_Type()
)
cItpAclComment.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclComment.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclComment.setDescription("A brief description used to document access list entries. The 'comment' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCgpa_Type = CItpTcPointCode
_CItpAclCgpa_Object = MibTableColumn
cItpAclCgpa = _CItpAclCgpa_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 14),
    _CItpAclCgpa_Type()
)
cItpAclCgpa.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCgpa.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCgpa.setDescription("The Calling Party Point Code. The 'cgpa' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCgpaMask_Type = CItpTcPointCodeMask
_CItpAclCgpaMask_Object = MibTableColumn
cItpAclCgpaMask = _CItpAclCgpaMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 15),
    _CItpAclCgpaMask_Type()
)
cItpAclCgpaMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCgpaMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCgpaMask.setDescription("The Calling Party Point Code mask. The 'cgpaMask' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCgpaSsn_Type = CItpTcSubSystemNumber
_CItpAclCgpaSsn_Object = MibTableColumn
cItpAclCgpaSsn = _CItpAclCgpaSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 16),
    _CItpAclCgpaSsn_Type()
)
cItpAclCgpaSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCgpaSsn.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCgpaSsn.setDescription("The Calling Party Point Code subsystem number. The 'cgpa' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCgpaSsnMask_Type = CItpTcSubSystemNumberMask
_CItpAclCgpaSsnMask_Object = MibTableColumn
cItpAclCgpaSsnMask = _CItpAclCgpaSsnMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 17),
    _CItpAclCgpaSsnMask_Type()
)
cItpAclCgpaSsnMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCgpaSsnMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCgpaSsnMask.setDescription("The Calling Party Point Code subsystem number Mask. The 'cgpa' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCdpa_Type = CItpTcPointCode
_CItpAclCdpa_Object = MibTableColumn
cItpAclCdpa = _CItpAclCdpa_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 18),
    _CItpAclCdpa_Type()
)
cItpAclCdpa.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCdpa.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCdpa.setDescription("The Called Party Point Code. The 'cdpa' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCdpaMask_Type = CItpTcPointCodeMask
_CItpAclCdpaMask_Object = MibTableColumn
cItpAclCdpaMask = _CItpAclCdpaMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 19),
    _CItpAclCdpaMask_Type()
)
cItpAclCdpaMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCdpaMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCdpaMask.setDescription("The Called Party Point Code mask. The 'cdpaMask' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCdpaSsn_Type = CItpTcSubSystemNumber
_CItpAclCdpaSsn_Object = MibTableColumn
cItpAclCdpaSsn = _CItpAclCdpaSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 20),
    _CItpAclCdpaSsn_Type()
)
cItpAclCdpaSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCdpaSsn.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCdpaSsn.setDescription("The Called Party Point Code subsystem number. The 'cdpa' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclCdpaSsnMask_Type = CItpTcSubSystemNumberMask
_CItpAclCdpaSsnMask_Object = MibTableColumn
cItpAclCdpaSsnMask = _CItpAclCdpaSsnMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 21),
    _CItpAclCdpaSsnMask_Type()
)
cItpAclCdpaSsnMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclCdpaSsnMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclCdpaSsnMask.setDescription("The Called Party Point Code subsystem number Mask. The 'cdpa' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclGtiSelector_Type = CItpTcGlobalTitleSelector
_CItpAclGtiSelector_Object = MibTableColumn
cItpAclGtiSelector = _CItpAclGtiSelector_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 22),
    _CItpAclGtiSelector_Type()
)
cItpAclGtiSelector.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclGtiSelector.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclGtiSelector.setDescription("The Global Title Selector. The 'selector' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclGtiTranslateType_Type = CItpTcTranslationType
_CItpAclGtiTranslateType_Object = MibTableColumn
cItpAclGtiTranslateType = _CItpAclGtiTranslateType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 23),
    _CItpAclGtiTranslateType_Type()
)
cItpAclGtiTranslateType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclGtiTranslateType.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclGtiTranslateType.setDescription("The Global Title Translate Type. The 'selector' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclGtiNumberingPlan_Type = CItpTcNumberingPlan
_CItpAclGtiNumberingPlan_Object = MibTableColumn
cItpAclGtiNumberingPlan = _CItpAclGtiNumberingPlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 24),
    _CItpAclGtiNumberingPlan_Type()
)
cItpAclGtiNumberingPlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclGtiNumberingPlan.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclGtiNumberingPlan.setDescription("The Global Title Numbering Plan. The 'selector' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclGtiNai_Type = CItpTcNAI
_CItpAclGtiNai_Object = MibTableColumn
cItpAclGtiNai = _CItpAclGtiNai_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 25),
    _CItpAclGtiNai_Type()
)
cItpAclGtiNai.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclGtiNai.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclGtiNai.setDescription("The Global Title nature of address indicator. The 'selector' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclGtiEsv_Type = CItpTcEncodingSchemeValue
_CItpAclGtiEsv_Object = MibTableColumn
cItpAclGtiEsv = _CItpAclGtiEsv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 26),
    _CItpAclGtiEsv_Type()
)
cItpAclGtiEsv.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclGtiEsv.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclGtiEsv.setDescription("The Global Title encoding scheme value. The 'selector' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclAft_Type = CItpTcPointCode
_CItpAclAft_Object = MibTableColumn
cItpAclAft = _CItpAclAft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 27),
    _CItpAclAft_Type()
)
cItpAclAft.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclAft.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclAft.setDescription("The Affected Point Code. The 'aft' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclAftMask_Type = CItpTcPointCodeMask
_CItpAclAftMask_Object = MibTableColumn
cItpAclAftMask = _CItpAclAftMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 28),
    _CItpAclAftMask_Type()
)
cItpAclAftMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclAftMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclAftMask.setDescription("The Affected Point Code mask. The 'aftMask' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclAftSsn_Type = CItpTcSubSystemNumber
_CItpAclAftSsn_Object = MibTableColumn
cItpAclAftSsn = _CItpAclAftSsn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 29),
    _CItpAclAftSsn_Type()
)
cItpAclAftSsn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclAftSsn.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclAftSsn.setDescription("The Affected Point Code subsystem number. The 'aft' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclAftSsnMask_Type = CItpTcSubSystemNumberMask
_CItpAclAftSsnMask_Object = MibTableColumn
cItpAclAftSsnMask = _CItpAclAftSsnMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 30),
    _CItpAclAftSsnMask_Type()
)
cItpAclAftSsnMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclAftSsnMask.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclAftSsnMask.setDescription("The Affected Point Code subsystem number Mask. The 'aft' bit in the cItpAclParameters object is used indicate whether this object has been specified.")
_CItpAclRowStatus_Type = RowStatus
_CItpAclRowStatus_Object = MibTableColumn
cItpAclRowStatus = _CItpAclRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 1, 2, 1, 1, 31),
    _CItpAclRowStatus_Type()
)
cItpAclRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cItpAclRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cItpAcl following the RowStatus textual convention.")
_CItpAclMIBConformance_ObjectIdentity = ObjectIdentity
cItpAclMIBConformance = _CItpAclMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 2)
)
_CItpAclMIBCompliances_ObjectIdentity = ObjectIdentity
cItpAclMIBCompliances = _CItpAclMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 2, 1)
)
_CItpAclMIBGroups_ObjectIdentity = ObjectIdentity
cItpAclMIBGroups = _CItpAclMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 2, 2)
)

# Managed Objects groups

cItpAclScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 2, 2, 1)
)
cItpAclScalarGroup.setObjects(
    ("CISCO-ITP-ACL-MIB", "cItpAclConfigLastChanged")
)
if mibBuilder.loadTexts:
    cItpAclScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclScalarGroup.setDescription("SP main objects.")

cItpAclAccessListGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 2, 2, 2)
)
cItpAclAccessListGroup.setObjects(
      *(("CISCO-ITP-ACL-MIB", "cItpAclAction"),
        ("CISCO-ITP-ACL-MIB", "cItpAclParameters"),
        ("CISCO-ITP-ACL-MIB", "cItpAclDpc"),
        ("CISCO-ITP-ACL-MIB", "cItpAclDpcMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclOpc"),
        ("CISCO-ITP-ACL-MIB", "cItpAclOpcMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclSi"),
        ("CISCO-ITP-ACL-MIB", "cItpAclPattern"),
        ("CISCO-ITP-ACL-MIB", "cItpAclOffset"),
        ("CISCO-ITP-ACL-MIB", "cItpAclComment"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCgpa"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCgpaMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCgpaSsn"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCgpaSsnMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCdpa"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCdpaMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCdpaSsn"),
        ("CISCO-ITP-ACL-MIB", "cItpAclCdpaSsnMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclGtiSelector"),
        ("CISCO-ITP-ACL-MIB", "cItpAclGtiTranslateType"),
        ("CISCO-ITP-ACL-MIB", "cItpAclGtiNumberingPlan"),
        ("CISCO-ITP-ACL-MIB", "cItpAclGtiNai"),
        ("CISCO-ITP-ACL-MIB", "cItpAclGtiEsv"),
        ("CISCO-ITP-ACL-MIB", "cItpAclAft"),
        ("CISCO-ITP-ACL-MIB", "cItpAclAftMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclAftSsn"),
        ("CISCO-ITP-ACL-MIB", "cItpAclAftSsnMask"),
        ("CISCO-ITP-ACL-MIB", "cItpAclRowStatus"))
)
if mibBuilder.loadTexts:
    cItpAclAccessListGroup.setStatus("current")
if mibBuilder.loadTexts:
    cItpAclAccessListGroup.setDescription("Signaling Point access control list objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cItpAclMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 227, 2, 1, 1)
)
cItpAclMIBCompliance.setObjects(
      *(("CISCO-ITP-ACL-MIB", "cItpAclScalarGroup"),
        ("CISCO-ITP-ACL-MIB", "cItpAclAccessListGroup"))
)
if mibBuilder.loadTexts:
    cItpAclMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cItpAclMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SP MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-ACL-MIB",
    **{"CItpAclAction": CItpAclAction,
       "ciscoItpAclMIB": ciscoItpAclMIB,
       "cItpAclMIBNotifs": cItpAclMIBNotifs,
       "cItpAclMIBObjects": cItpAclMIBObjects,
       "cItpAclScalars": cItpAclScalars,
       "cItpAclConfigLastChanged": cItpAclConfigLastChanged,
       "cItpAclConfig": cItpAclConfig,
       "cItpAclTable": cItpAclTable,
       "cItpAclTableEntry": cItpAclTableEntry,
       "cItpAclId": cItpAclId,
       "cItpAclEntryType": cItpAclEntryType,
       "cItpAclEntryNumber": cItpAclEntryNumber,
       "cItpAclAction": cItpAclAction,
       "cItpAclParameters": cItpAclParameters,
       "cItpAclDpc": cItpAclDpc,
       "cItpAclDpcMask": cItpAclDpcMask,
       "cItpAclOpc": cItpAclOpc,
       "cItpAclOpcMask": cItpAclOpcMask,
       "cItpAclSi": cItpAclSi,
       "cItpAclPattern": cItpAclPattern,
       "cItpAclOffset": cItpAclOffset,
       "cItpAclComment": cItpAclComment,
       "cItpAclCgpa": cItpAclCgpa,
       "cItpAclCgpaMask": cItpAclCgpaMask,
       "cItpAclCgpaSsn": cItpAclCgpaSsn,
       "cItpAclCgpaSsnMask": cItpAclCgpaSsnMask,
       "cItpAclCdpa": cItpAclCdpa,
       "cItpAclCdpaMask": cItpAclCdpaMask,
       "cItpAclCdpaSsn": cItpAclCdpaSsn,
       "cItpAclCdpaSsnMask": cItpAclCdpaSsnMask,
       "cItpAclGtiSelector": cItpAclGtiSelector,
       "cItpAclGtiTranslateType": cItpAclGtiTranslateType,
       "cItpAclGtiNumberingPlan": cItpAclGtiNumberingPlan,
       "cItpAclGtiNai": cItpAclGtiNai,
       "cItpAclGtiEsv": cItpAclGtiEsv,
       "cItpAclAft": cItpAclAft,
       "cItpAclAftMask": cItpAclAftMask,
       "cItpAclAftSsn": cItpAclAftSsn,
       "cItpAclAftSsnMask": cItpAclAftSsnMask,
       "cItpAclRowStatus": cItpAclRowStatus,
       "cItpAclMIBConformance": cItpAclMIBConformance,
       "cItpAclMIBCompliances": cItpAclMIBCompliances,
       "cItpAclMIBCompliance": cItpAclMIBCompliance,
       "cItpAclMIBGroups": cItpAclMIBGroups,
       "cItpAclScalarGroup": cItpAclScalarGroup,
       "cItpAclAccessListGroup": cItpAclAccessListGroup}
)
