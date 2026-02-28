# SNMP MIB module (DOCS-SUBMGT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-SUBMGT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:28:20 2026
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

(docsIfCmtsCmStatusEntry,
 docsIfCmtsCmStatusIndex) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfCmtsCmStatusEntry",
    "docsIfCmtsCmStatusIndex")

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

docsSubMgt = ModuleIdentity(
    (1, 3, 6, 1, 3, 83, 4)
)
if mibBuilder.loadTexts:
    docsSubMgt.setLastUpdated("200503220000Z")
if mibBuilder.loadTexts:
    docsSubMgt.setOrganization("IETF IPCDN Working Group")
if mibBuilder.loadTexts:
    docsSubMgt.setContactInfo(" Wilson Sawyer Postal: Arris Interactive 6 Riverside Drive Andover, MA 01810 U.S.A. Phone: +1 978 946 4711 E-mail: wsawyer@ieee.org")
if mibBuilder.loadTexts:
    docsSubMgt.setDescription("This is the CMTS centric subscriber management MIB for DOCSIS compliant CMTS. This will be rooted in experimental space with a future transition to be incorporated into the cable device MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IpV4orV6Addr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "An IP V4 or V6 address expressed as an octet string. The zero length string is equal to both 0.0.0.0 and the IPv6 :0 address."


# MIB Managed Objects in the order of their OIDs

_DocsSubMgtObjects_ObjectIdentity = ObjectIdentity
docsSubMgtObjects = _DocsSubMgtObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 83, 4, 1)
)
_DocsSubMgtCpeControlTable_Object = MibTable
docsSubMgtCpeControlTable = _DocsSubMgtCpeControlTable_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 1)
)
if mibBuilder.loadTexts:
    docsSubMgtCpeControlTable.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlTable.setDescription("This table extends the docsIfCmtsCmStatusTable and adds 4 objects which reflect the state of subscriber management on a particular CM.")
_DocsSubMgtCpeControlEntry_Object = MibTableRow
docsSubMgtCpeControlEntry = _DocsSubMgtCpeControlEntry_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 1, 1)
)
if mibBuilder.loadTexts:
    docsSubMgtCpeControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlEntry.setDescription("A row in the docsSubMgtCpeControlTable. All the values are either set from the system default, or are set from objects included in the DOCSIS registration request sent upstream to the CMTS from the CM.")


class _DocsSubMgtCpeControlMaxCpeIp_Type(Integer32):
    """Custom type docsSubMgtCpeControlMaxCpeIp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtCpeControlMaxCpeIp_Type.__name__ = "Integer32"
_DocsSubMgtCpeControlMaxCpeIp_Object = MibTableColumn
docsSubMgtCpeControlMaxCpeIp = _DocsSubMgtCpeControlMaxCpeIp_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 1, 1, 1),
    _DocsSubMgtCpeControlMaxCpeIp_Type()
)
docsSubMgtCpeControlMaxCpeIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlMaxCpeIp.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlMaxCpeIp.setDescription("The number of simultaneous IP addresses permitted behind the CM. If this is set to zero, all CPE traffic from the CM is dropped. If the provisioning object corresponding to docsSubMgtCpeIpTable includes more CPE IP address entries for this modem than the value of this object, then this object is set to the count of the number of rows in docsSubMgtCpeIpTable that have the same docsIfCmtsCmStatusIndex value. (E.g. if the CM has 5 IP addresses specified for it, this value is 5). This limit applies to learned and docsis-provisioned entries, but does not limit entries added through some administrative process at the CMTS. If not set through DOCSIS provisioning, this object defaults to docsSubMgtCpeMaxIpDefault. Note that this object is only meaningful if docsSubMgtCpeControlActive is true.")
_DocsSubMgtCpeControlActive_Type = TruthValue
_DocsSubMgtCpeControlActive_Object = MibTableColumn
docsSubMgtCpeControlActive = _DocsSubMgtCpeControlActive_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 1, 1, 2),
    _DocsSubMgtCpeControlActive_Type()
)
docsSubMgtCpeControlActive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlActive.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlActive.setDescription("If this is set to true, CMTS based CPE control is active and all the actions required by the various filter tables and controls apply at the CMTS. If this is set to false, no subscriber management filtering is done at the CMTS (but other filters may apply). If not set through DOCSIS provisioning, this object defaults to docsSubMgtCpeActiveDefault.")
_DocsSubMgtCpeControlLearnable_Type = TruthValue
_DocsSubMgtCpeControlLearnable_Object = MibTableColumn
docsSubMgtCpeControlLearnable = _DocsSubMgtCpeControlLearnable_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 1, 1, 3),
    _DocsSubMgtCpeControlLearnable_Type()
)
docsSubMgtCpeControlLearnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlLearnable.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlLearnable.setDescription("If this is set to true, the CMTS may learn up to docsSubMgtMaxCpeIp addresses (less any DOCSIS-provisioned entries) related to this CM. Those IP addresses are added (by internal process) to the docsSubMgtCpeIpTable. The nature of the learning mechanism is not specified here. If not set through DOCSIS provisioning, this object defaults to docsSubMgtCpeLearnableDefault. Note that this object is only meaningful if docsSubMgtCpeControlActive is true.")
_DocsSubMgtCpeControlReset_Type = TruthValue
_DocsSubMgtCpeControlReset_Object = MibTableColumn
docsSubMgtCpeControlReset = _DocsSubMgtCpeControlReset_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 1, 1, 4),
    _DocsSubMgtCpeControlReset_Type()
)
docsSubMgtCpeControlReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlReset.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeControlReset.setDescription("This object always returns false on read. If this object is set to true, the rows with 'learned' addresses in docsSubMgtCpeIpTable for this CM are deleted from that table.")


class _DocsSubMgtCpeMaxIpDefault_Type(Integer32):
    """Custom type docsSubMgtCpeMaxIpDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtCpeMaxIpDefault_Type.__name__ = "Integer32"
_DocsSubMgtCpeMaxIpDefault_Object = MibScalar
docsSubMgtCpeMaxIpDefault = _DocsSubMgtCpeMaxIpDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 2),
    _DocsSubMgtCpeMaxIpDefault_Type()
)
docsSubMgtCpeMaxIpDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeMaxIpDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeMaxIpDefault.setDescription("The default value for docsSubMgtCpeControlMaxCpeIp if not signaled in the DOCSIS Registration request. Upon initial CMTS initialization, this defaults to 16.")
_DocsSubMgtCpeActiveDefault_Type = TruthValue
_DocsSubMgtCpeActiveDefault_Object = MibScalar
docsSubMgtCpeActiveDefault = _DocsSubMgtCpeActiveDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 3),
    _DocsSubMgtCpeActiveDefault_Type()
)
docsSubMgtCpeActiveDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeActiveDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeActiveDefault.setDescription("The default value for docsSubMgtCpeControlActive if not signaled in the DOCSIS Registration request. Upon initial CMTS initialization, this defaults to false.")
_DocsSubMgtCpeLearnableDefault_Type = TruthValue
_DocsSubMgtCpeLearnableDefault_Object = MibScalar
docsSubMgtCpeLearnableDefault = _DocsSubMgtCpeLearnableDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 4),
    _DocsSubMgtCpeLearnableDefault_Type()
)
docsSubMgtCpeLearnableDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCpeLearnableDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeLearnableDefault.setDescription("The default value for docsSubMgtCpeControlLearnable if not signaled in the DOCSIS Registration request. Upon initial CMTS initialization, this defaults to true.")
_DocsSubMgtCpeIpTable_Object = MibTable
docsSubMgtCpeIpTable = _DocsSubMgtCpeIpTable_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 5)
)
if mibBuilder.loadTexts:
    docsSubMgtCpeIpTable.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpTable.setDescription("A table of CPE IP addresses known on a per CM basis.")
_DocsSubMgtCpeIpEntry_Object = MibTableRow
docsSubMgtCpeIpEntry = _DocsSubMgtCpeIpEntry_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 5, 1)
)
docsSubMgtCpeIpEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmStatusIndex"),
    (0, "DOCS-SUBMGT-MIB", "docsSubMgtCpeIpIndex"),
)
if mibBuilder.loadTexts:
    docsSubMgtCpeIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpEntry.setDescription("An entry in the docsSubMgtCpeIpTable. The first index is the specific modem we're referring to, the second index is the specific CPE IP entry.")


class _DocsSubMgtCpeIpIndex_Type(Integer32):
    """Custom type docsSubMgtCpeIpIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_DocsSubMgtCpeIpIndex_Type.__name__ = "Integer32"
_DocsSubMgtCpeIpIndex_Object = MibTableColumn
docsSubMgtCpeIpIndex = _DocsSubMgtCpeIpIndex_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 5, 1, 1),
    _DocsSubMgtCpeIpIndex_Type()
)
docsSubMgtCpeIpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpIndex.setDescription("The index of this CPE IP address relative to the indexed CM. An entry is created either through the included CPE IP addresses in the provisioning object, or via learning. If a CMTS receives an IP packet from a CM that contains a source IP address which does not match one of the docsSubMgtCpeIpAddr entries for this CM, one of two things occurs. If the number of entries is less than docsSubMgtCpeControlMaxCpeIp, the source address is added to the table and the packet is forwarded. If the number of entries equals the docsSubMgtCpeControlMaxCpeIp, AND docsSubMgtCpeControlActive is true, then the packet is dropped. Otherwise the packet is forwarded. ")
_DocsSubMgtCpeIpAddr_Type = IpV4orV6Addr
_DocsSubMgtCpeIpAddr_Object = MibTableColumn
docsSubMgtCpeIpAddr = _DocsSubMgtCpeIpAddr_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 5, 1, 2),
    _DocsSubMgtCpeIpAddr_Type()
)
docsSubMgtCpeIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpAddr.setDescription("The IP address either set from provisioning or learned via wiretapping. See docsSubMgtCpeIpIndex for the mechanism.")
_DocsSubMgtCpeIpLearned_Type = TruthValue
_DocsSubMgtCpeIpLearned_Object = MibTableColumn
docsSubMgtCpeIpLearned = _DocsSubMgtCpeIpLearned_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 5, 1, 3),
    _DocsSubMgtCpeIpLearned_Type()
)
docsSubMgtCpeIpLearned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpLearned.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeIpLearned.setDescription("If true, this entry was learned from IP packets sent upstream rather than from the provisioning objects.")


class _DocsSubMgtCpeType_Type(Integer32):
    """Custom type docsSubMgtCpeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("cpe", 1),
          ("ps", 2),
          ("mta", 3),
          ("stb", 4))
    )


_DocsSubMgtCpeType_Type.__name__ = "Integer32"
_DocsSubMgtCpeType_Object = MibTableColumn
docsSubMgtCpeType = _DocsSubMgtCpeType_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 5, 1, 4),
    _DocsSubMgtCpeType_Type()
)
docsSubMgtCpeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsSubMgtCpeType.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCpeType.setDescription(" The type of CPE based on the classification below: 'cpe' Regular CPE clients. 'ps' CableHome Portal Server (PS) 'mta' PacketCable Multimedia Terminal Adapter (MTA) 'stb' Digital Setop Box (STB).")
_DocsSubMgtPktFilterTable_Object = MibTable
docsSubMgtPktFilterTable = _DocsSubMgtPktFilterTable_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6)
)
if mibBuilder.loadTexts:
    docsSubMgtPktFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterTable.setDescription("A table of filter or classifier criteria. Classifiers are assigned by group to the individual CMs. That assignment is made via the configuration objects sent upstream from the CM to the CMTS during registration.")
_DocsSubMgtPktFilterEntry_Object = MibTableRow
docsSubMgtPktFilterEntry = _DocsSubMgtPktFilterEntry_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1)
)
docsSubMgtPktFilterEntry.setIndexNames(
    (0, "DOCS-SUBMGT-MIB", "docsSubMgtPktFilterGroup"),
    (0, "DOCS-SUBMGT-MIB", "docsSubMgtPktFilterIndex"),
)
if mibBuilder.loadTexts:
    docsSubMgtPktFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterEntry.setDescription("An entry in the docsSubMgtPktFilterTable.")


class _DocsSubMgtPktFilterGroup_Type(Integer32):
    """Custom type docsSubMgtPktFilterGroup based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_DocsSubMgtPktFilterGroup_Type.__name__ = "Integer32"
_DocsSubMgtPktFilterGroup_Object = MibTableColumn
docsSubMgtPktFilterGroup = _DocsSubMgtPktFilterGroup_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 1),
    _DocsSubMgtPktFilterGroup_Type()
)
docsSubMgtPktFilterGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterGroup.setDescription("Identifies an ordered group of filters. Each modem may be associated with a filter group for its upstream traffic (docsSubMgtCmFilterUpstream) and a filter group for its downstream traffic (docsSubMgtCmFilterDownstream). Typically, many modems will use the same filter group.")


class _DocsSubMgtPktFilterIndex_Type(Integer32):
    """Custom type docsSubMgtPktFilterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1024),
    )


_DocsSubMgtPktFilterIndex_Type.__name__ = "Integer32"
_DocsSubMgtPktFilterIndex_Object = MibTableColumn
docsSubMgtPktFilterIndex = _DocsSubMgtPktFilterIndex_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 2),
    _DocsSubMgtPktFilterIndex_Type()
)
docsSubMgtPktFilterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterIndex.setDescription("An index which describes the ordering of a set of filter specifications within the group. Filters are applied in index order.")


class _DocsSubMgtPktFilterSrcAddr_Type(IpV4orV6Addr):
    """Custom type docsSubMgtPktFilterSrcAddr based on IpV4orV6Addr"""
    defaultHexValue = ""


_DocsSubMgtPktFilterSrcAddr_Type.__name__ = "IpV4orV6Addr"
_DocsSubMgtPktFilterSrcAddr_Object = MibTableColumn
docsSubMgtPktFilterSrcAddr = _DocsSubMgtPktFilterSrcAddr_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 3),
    _DocsSubMgtPktFilterSrcAddr_Type()
)
docsSubMgtPktFilterSrcAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterSrcAddr.setDescription("The source IP address to match in the packet to be classified. By default, this is the all-zero's IP v4 and v6 address. A packet matches the SrcAddr filter if the following is true: AND (FilterSrcAddr, FilterSrcMask) == AND (Packet SrcAddr, FilterSrcMask). The mask value is applied to both the match value in this table and to the packet IP address.")


class _DocsSubMgtPktFilterSrcMask_Type(IpV4orV6Addr):
    """Custom type docsSubMgtPktFilterSrcMask based on IpV4orV6Addr"""
    defaultHexValue = ""


_DocsSubMgtPktFilterSrcMask_Type.__name__ = "IpV4orV6Addr"
_DocsSubMgtPktFilterSrcMask_Object = MibTableColumn
docsSubMgtPktFilterSrcMask = _DocsSubMgtPktFilterSrcMask_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 4),
    _DocsSubMgtPktFilterSrcMask_Type()
)
docsSubMgtPktFilterSrcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterSrcMask.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterSrcMask.setDescription("A bit mask that is to be applied to the source address prior to matching. This, taken with the SrcAddr specifies a matching criteria. By default, the pair specifies a filter which matches all source addresses. This mask is not necessarily the same as a subnet mask, but for IPv4 addresses the 1's bits must be leftmost and contiguous. IPv6 masks have no such restriction.")


class _DocsSubMgtPktFilterDstAddr_Type(IpV4orV6Addr):
    """Custom type docsSubMgtPktFilterDstAddr based on IpV4orV6Addr"""
    defaultHexValue = ""


_DocsSubMgtPktFilterDstAddr_Type.__name__ = "IpV4orV6Addr"
_DocsSubMgtPktFilterDstAddr_Object = MibTableColumn
docsSubMgtPktFilterDstAddr = _DocsSubMgtPktFilterDstAddr_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 5),
    _DocsSubMgtPktFilterDstAddr_Type()
)
docsSubMgtPktFilterDstAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterDstAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterDstAddr.setDescription("The destination IP address to match in the packet to be classified. By default, this is the all-zero's IP v4 and v6 address. A packet matches the DstAddr filter if the following is true: AND (FilterDstAddr, FilterDstMask) == AND (Packet DstAddr, FilterDstMask). The mask value is applied to both the match value in this table and to the packet IP address.")


class _DocsSubMgtPktFilterDstMask_Type(IpV4orV6Addr):
    """Custom type docsSubMgtPktFilterDstMask based on IpV4orV6Addr"""
    defaultHexValue = ""


_DocsSubMgtPktFilterDstMask_Type.__name__ = "IpV4orV6Addr"
_DocsSubMgtPktFilterDstMask_Object = MibTableColumn
docsSubMgtPktFilterDstMask = _DocsSubMgtPktFilterDstMask_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 6),
    _DocsSubMgtPktFilterDstMask_Type()
)
docsSubMgtPktFilterDstMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterDstMask.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterDstMask.setDescription("A bit mask that is to be applied to the destination address prior to matching. This, taken with the DstAddr specifies a matching criteria. By default, the pair specifies a filter which matches all destination addresses. This mask is not necessarily the same as a subnet mask, but for IPv4 addresses the 1's bits must be leftmost and contiguous. IPv6 masks have no such restriction.")


class _DocsSubMgtPktFilterUlp_Type(Integer32):
    """Custom type docsSubMgtPktFilterUlp based on Integer32"""
    defaultValue = 256

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_DocsSubMgtPktFilterUlp_Type.__name__ = "Integer32"
_DocsSubMgtPktFilterUlp_Object = MibTableColumn
docsSubMgtPktFilterUlp = _DocsSubMgtPktFilterUlp_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 7),
    _DocsSubMgtPktFilterUlp_Type()
)
docsSubMgtPktFilterUlp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterUlp.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterUlp.setDescription("Upper level protocol to match. If this value is 256, matches ALL ULP values. Otherwise, this matches the specific protocol value. Note that if the packet ULP is either 6 (tcp) or 17 (udp), then docsSubMgtPktTcpUdpFilterTable must also be consulted (if its entry exists) to see if this entry matches. Obviously, if this value is neither tcp, udp nor 256, then that table need not be matched against.")


class _DocsSubMgtPktFilterTosValue_Type(OctetString):
    """Custom type docsSubMgtPktFilterTosValue based on OctetString"""
    defaultHexValue = "00"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsSubMgtPktFilterTosValue_Type.__name__ = "OctetString"
_DocsSubMgtPktFilterTosValue_Object = MibTableColumn
docsSubMgtPktFilterTosValue = _DocsSubMgtPktFilterTosValue_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 8),
    _DocsSubMgtPktFilterTosValue_Type()
)
docsSubMgtPktFilterTosValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterTosValue.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterTosValue.setDescription("The TOS value to match in the IP packet.")


class _DocsSubMgtPktFilterTosMask_Type(OctetString):
    """Custom type docsSubMgtPktFilterTosMask based on OctetString"""
    defaultHexValue = "00"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsSubMgtPktFilterTosMask_Type.__name__ = "OctetString"
_DocsSubMgtPktFilterTosMask_Object = MibTableColumn
docsSubMgtPktFilterTosMask = _DocsSubMgtPktFilterTosMask_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 9),
    _DocsSubMgtPktFilterTosMask_Type()
)
docsSubMgtPktFilterTosMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterTosMask.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterTosMask.setDescription("The mask to apply against the TOS value to be matched in the IP packet. The default for both these objects taken together matches all TOS values. A packet matches this filter if the following is true: AND (FilterTosValue, FilterTosMask) == AND (Packet TOS Value, FilterTosMask).")


class _DocsSubMgtPktFilterAction_Type(Integer32):
    """Custom type docsSubMgtPktFilterAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("accept", 1),
          ("drop", 2))
    )


_DocsSubMgtPktFilterAction_Type.__name__ = "Integer32"
_DocsSubMgtPktFilterAction_Object = MibTableColumn
docsSubMgtPktFilterAction = _DocsSubMgtPktFilterAction_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 10),
    _DocsSubMgtPktFilterAction_Type()
)
docsSubMgtPktFilterAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterAction.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterAction.setDescription("The action to take upon this filter matching. Accept means to accept the packet for further processing. Drop means to drop the packet.")
_DocsSubMgtPktFilterMatches_Type = Counter32
_DocsSubMgtPktFilterMatches_Object = MibTableColumn
docsSubMgtPktFilterMatches = _DocsSubMgtPktFilterMatches_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 11),
    _DocsSubMgtPktFilterMatches_Type()
)
docsSubMgtPktFilterMatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterMatches.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterMatches.setDescription("This object counts the number of times this specific rule has been matched. This is incremented any time this rule is encountered and all components match. It is only incremented for the first (lowest-indexed) filter matching a packet.")
_DocsSubMgtPktFilterStatus_Type = RowStatus
_DocsSubMgtPktFilterStatus_Object = MibTableColumn
docsSubMgtPktFilterStatus = _DocsSubMgtPktFilterStatus_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 6, 1, 12),
    _DocsSubMgtPktFilterStatus_Type()
)
docsSubMgtPktFilterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPktFilterStatus.setDescription("Standard rowStatus object for creating this row. Any object in this row which is writable may be changed at any time while the row is active.")
_DocsSubMgtTcpUdpFilterTable_Object = MibTable
docsSubMgtTcpUdpFilterTable = _DocsSubMgtTcpUdpFilterTable_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7)
)
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpFilterTable.setDescription("This is an adjunct to docsSubMgtPktFilterTable. It provides optional filtering based on elements in TCP or UDP headers. This table is separate from docsSubMgtPktFilterTable only because it is expected to be used more rarely. This table is not consulted unless the upper-layer protocol is TCP, UDP, or 'any'.")
_DocsSubMgtTcpUdpFilterEntry_Object = MibTableRow
docsSubMgtTcpUdpFilterEntry = _DocsSubMgtTcpUdpFilterEntry_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7, 1)
)
docsSubMgtTcpUdpFilterEntry.setIndexNames(
    (0, "DOCS-SUBMGT-MIB", "docsSubMgtPktFilterGroup"),
    (0, "DOCS-SUBMGT-MIB", "docsSubMgtPktFilterIndex"),
)
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpFilterEntry.setDescription("Defines filtering criteria for TCP and UDP headers.")


class _DocsSubMgtTcpUdpSrcPort_Type(Integer32):
    """Custom type docsSubMgtTcpUdpSrcPort based on Integer32"""
    defaultValue = 65536

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_DocsSubMgtTcpUdpSrcPort_Type.__name__ = "Integer32"
_DocsSubMgtTcpUdpSrcPort_Object = MibTableColumn
docsSubMgtTcpUdpSrcPort = _DocsSubMgtTcpUdpSrcPort_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7, 1, 1),
    _DocsSubMgtTcpUdpSrcPort_Type()
)
docsSubMgtTcpUdpSrcPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpSrcPort.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpSrcPort.setDescription("The source port to match. 65536 matches any value in the TCP or UDP source port field.")


class _DocsSubMgtTcpUdpDstPort_Type(Integer32):
    """Custom type docsSubMgtTcpUdpDstPort based on Integer32"""
    defaultValue = 65536

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_DocsSubMgtTcpUdpDstPort_Type.__name__ = "Integer32"
_DocsSubMgtTcpUdpDstPort_Object = MibTableColumn
docsSubMgtTcpUdpDstPort = _DocsSubMgtTcpUdpDstPort_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7, 1, 2),
    _DocsSubMgtTcpUdpDstPort_Type()
)
docsSubMgtTcpUdpDstPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpDstPort.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpDstPort.setDescription("The destination port to match. 65536 matches any value in the TCP or UDP destination port field.")


class _DocsSubMgtTcpFlagValues_Type(Bits):
    """Custom type docsSubMgtTcpFlagValues based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("urgent", 0),
          ("ack", 1),
          ("push", 2),
          ("reset", 3),
          ("syn", 4),
          ("fin", 5))
    )

_DocsSubMgtTcpFlagValues_Type.__name__ = "Bits"
_DocsSubMgtTcpFlagValues_Object = MibTableColumn
docsSubMgtTcpFlagValues = _DocsSubMgtTcpFlagValues_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7, 1, 3),
    _DocsSubMgtTcpFlagValues_Type()
)
docsSubMgtTcpFlagValues.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtTcpFlagValues.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpFlagValues.setDescription("The value of the flags of interest. The value of this object MUST always be a subset (proper or otherwise) of docsSubMgtTcpFlagMask. An attempt to violate this constraint returns an inconsistentValue error for an SNMPv2 or v3 agent and a badValue error for an SNMPv1 agent.")


class _DocsSubMgtTcpFlagMask_Type(Bits):
    """Custom type docsSubMgtTcpFlagMask based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("urgent", 0),
          ("ack", 1),
          ("push", 2),
          ("reset", 3),
          ("syn", 4),
          ("fin", 5))
    )

_DocsSubMgtTcpFlagMask_Type.__name__ = "Bits"
_DocsSubMgtTcpFlagMask_Object = MibTableColumn
docsSubMgtTcpFlagMask = _DocsSubMgtTcpFlagMask_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7, 1, 4),
    _DocsSubMgtTcpFlagMask_Type()
)
docsSubMgtTcpFlagMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtTcpFlagMask.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpFlagMask.setDescription("This bit set indicates the flags of interest in the TCP header for the packet to be matched. For example to match all packets where the urgent bit is set, but that are not either syn or fin, the value of docsSubMgtTcpFlagValues would be { urgent }, and the value of this object would be { urgent, syn, fin }")
_DocsSubMgtTcpUdpStatus_Type = RowStatus
_DocsSubMgtTcpUdpStatus_Object = MibTableColumn
docsSubMgtTcpUdpStatus = _DocsSubMgtTcpUdpStatus_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 7, 1, 5),
    _DocsSubMgtTcpUdpStatus_Type()
)
docsSubMgtTcpUdpStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtTcpUdpStatus.setDescription("Standard row object for this table. Any object in the conceptual row may be modified regardless of whether this row is active or not.")
_DocsSubMgtCmFilterTable_Object = MibTable
docsSubMgtCmFilterTable = _DocsSubMgtCmFilterTable_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8)
)
if mibBuilder.loadTexts:
    docsSubMgtCmFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterTable.setDescription("Binds filter groups to modems. This table identifies for each modem the upstream and downstream filter groups that apply to packets for that modem. Zero is used as a distinguished value to mean no filter group.")
_DocsSubMgtCmFilterEntry_Object = MibTableRow
docsSubMgtCmFilterEntry = _DocsSubMgtCmFilterEntry_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1)
)
if mibBuilder.loadTexts:
    docsSubMgtCmFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterEntry.setDescription("Binds a filter group to each direction of traffic for a modem.")


class _DocsSubMgtSubFilterDownstream_Type(Integer32):
    """Custom type docsSubMgtSubFilterDownstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtSubFilterDownstream_Type.__name__ = "Integer32"
_DocsSubMgtSubFilterDownstream_Object = MibTableColumn
docsSubMgtSubFilterDownstream = _DocsSubMgtSubFilterDownstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 1),
    _DocsSubMgtSubFilterDownstream_Type()
)
docsSubMgtSubFilterDownstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterDownstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterDownstream.setDescription("The filter group applied to traffic destined for subscribers attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtSubFilterDownDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS during registration. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic destined to hosts attached to this CM.")


class _DocsSubMgtSubFilterUpstream_Type(Integer32):
    """Custom type docsSubMgtSubFilterUpstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtSubFilterUpstream_Type.__name__ = "Integer32"
_DocsSubMgtSubFilterUpstream_Object = MibTableColumn
docsSubMgtSubFilterUpstream = _DocsSubMgtSubFilterUpstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 2),
    _DocsSubMgtSubFilterUpstream_Type()
)
docsSubMgtSubFilterUpstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterUpstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterUpstream.setDescription("The filter group applied to traffic originating from subscribers attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtSubFilterUpDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic originating from hosts attached to this CM.")


class _DocsSubMgtCmFilterDownstream_Type(Integer32):
    """Custom type docsSubMgtCmFilterDownstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtCmFilterDownstream_Type.__name__ = "Integer32"
_DocsSubMgtCmFilterDownstream_Object = MibTableColumn
docsSubMgtCmFilterDownstream = _DocsSubMgtCmFilterDownstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 3),
    _DocsSubMgtCmFilterDownstream_Type()
)
docsSubMgtCmFilterDownstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterDownstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterDownstream.setDescription("The filter group applied to traffic destined for the referenced CM itself. This is set upon row creation to either the default (docsSubMgtCmFilterDownDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS during registration. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic destined to this CM.")


class _DocsSubMgtCmFilterUpstream_Type(Integer32):
    """Custom type docsSubMgtCmFilterUpstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtCmFilterUpstream_Type.__name__ = "Integer32"
_DocsSubMgtCmFilterUpstream_Object = MibTableColumn
docsSubMgtCmFilterUpstream = _DocsSubMgtCmFilterUpstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 4),
    _DocsSubMgtCmFilterUpstream_Type()
)
docsSubMgtCmFilterUpstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterUpstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterUpstream.setDescription("The filter group applied to traffic originating from the referenced CM itself. This is set upon row creation to either the default (docsSubMgtCmFilterUpDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic originating from this CM.")


class _DocsSubMgtPsFilterDownstream_Type(Integer32):
    """Custom type docsSubMgtPsFilterDownstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtPsFilterDownstream_Type.__name__ = "Integer32"
_DocsSubMgtPsFilterDownstream_Object = MibTableColumn
docsSubMgtPsFilterDownstream = _DocsSubMgtPsFilterDownstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 5),
    _DocsSubMgtPsFilterDownstream_Type()
)
docsSubMgtPsFilterDownstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterDownstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterDownstream.setDescription("The filter group applied to traffic destined for CableHome portal servers attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtPsFilterDownDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS during registration. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic destined to portal servers attached to this CM.")


class _DocsSubMgtPsFilterUpstream_Type(Integer32):
    """Custom type docsSubMgtPsFilterUpstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtPsFilterUpstream_Type.__name__ = "Integer32"
_DocsSubMgtPsFilterUpstream_Object = MibTableColumn
docsSubMgtPsFilterUpstream = _DocsSubMgtPsFilterUpstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 6),
    _DocsSubMgtPsFilterUpstream_Type()
)
docsSubMgtPsFilterUpstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterUpstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterUpstream.setDescription("The filter group applied to traffic originating from CableHome portal servers attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtPsFilterUpDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic originating from portal servers attached to this CM.")


class _DocsSubMgtMtaFilterDownstream_Type(Integer32):
    """Custom type docsSubMgtMtaFilterDownstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtMtaFilterDownstream_Type.__name__ = "Integer32"
_DocsSubMgtMtaFilterDownstream_Object = MibTableColumn
docsSubMgtMtaFilterDownstream = _DocsSubMgtMtaFilterDownstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 7),
    _DocsSubMgtMtaFilterDownstream_Type()
)
docsSubMgtMtaFilterDownstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterDownstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterDownstream.setDescription("The filter group applied to traffic destined for MTAs attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtMtaFilterDownDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS during registration. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic destined to MTAs attached to this CM.")


class _DocsSubMgtMtaFilterUpstream_Type(Integer32):
    """Custom type docsSubMgtMtaFilterUpstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtMtaFilterUpstream_Type.__name__ = "Integer32"
_DocsSubMgtMtaFilterUpstream_Object = MibTableColumn
docsSubMgtMtaFilterUpstream = _DocsSubMgtMtaFilterUpstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 8),
    _DocsSubMgtMtaFilterUpstream_Type()
)
docsSubMgtMtaFilterUpstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterUpstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterUpstream.setDescription("The filter group applied to traffic originating from MTAs attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtMtaFilterUpDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic originating from MTAs attached to this CM.")


class _DocsSubMgtStbFilterDownstream_Type(Integer32):
    """Custom type docsSubMgtStbFilterDownstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtStbFilterDownstream_Type.__name__ = "Integer32"
_DocsSubMgtStbFilterDownstream_Object = MibTableColumn
docsSubMgtStbFilterDownstream = _DocsSubMgtStbFilterDownstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 9),
    _DocsSubMgtStbFilterDownstream_Type()
)
docsSubMgtStbFilterDownstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterDownstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterDownstream.setDescription("The filter group applied to traffic destined for STBs attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtStbFilterDownDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS during registration. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic destined to STBs attached to this CM.")


class _DocsSubMgtStbFilterUpstream_Type(Integer32):
    """Custom type docsSubMgtStbFilterUpstream based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtStbFilterUpstream_Type.__name__ = "Integer32"
_DocsSubMgtStbFilterUpstream_Object = MibTableColumn
docsSubMgtStbFilterUpstream = _DocsSubMgtStbFilterUpstream_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 8, 1, 10),
    _DocsSubMgtStbFilterUpstream_Type()
)
docsSubMgtStbFilterUpstream.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterUpstream.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterUpstream.setDescription("The filter group applied to traffic originating from STBs attached to the referenced CM. This is set upon row creation to either the default (docsSubMgtStbFilterUpDefault), or to the value in the provisioning object sent upstream from the CM to the CMTS. The value of this object is a pointer into the docsSubMgtPktFilterTable and refers to all filter rows with matching docsSubMgtPktFilterGroup indices. If there are no matching filter rows in that table, or if this object is set to zero, no filtering is applied to traffic originating from STBs attached to this CM.")


class _DocsSubMgtSubFilterDownDefault_Type(Integer32):
    """Custom type docsSubMgtSubFilterDownDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtSubFilterDownDefault_Type.__name__ = "Integer32"
_DocsSubMgtSubFilterDownDefault_Object = MibScalar
docsSubMgtSubFilterDownDefault = _DocsSubMgtSubFilterDownDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 9),
    _DocsSubMgtSubFilterDownDefault_Type()
)
docsSubMgtSubFilterDownDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterDownDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterDownDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtSubFilterDownstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtSubFilterUpDefault_Type(Integer32):
    """Custom type docsSubMgtSubFilterUpDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtSubFilterUpDefault_Type.__name__ = "Integer32"
_DocsSubMgtSubFilterUpDefault_Object = MibScalar
docsSubMgtSubFilterUpDefault = _DocsSubMgtSubFilterUpDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 10),
    _DocsSubMgtSubFilterUpDefault_Type()
)
docsSubMgtSubFilterUpDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterUpDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtSubFilterUpDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtSubFilterUpstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtCmFilterDownDefault_Type(Integer32):
    """Custom type docsSubMgtCmFilterDownDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtCmFilterDownDefault_Type.__name__ = "Integer32"
_DocsSubMgtCmFilterDownDefault_Object = MibScalar
docsSubMgtCmFilterDownDefault = _DocsSubMgtCmFilterDownDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 11),
    _DocsSubMgtCmFilterDownDefault_Type()
)
docsSubMgtCmFilterDownDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterDownDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterDownDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtCmFilterDownstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtCmFilterUpDefault_Type(Integer32):
    """Custom type docsSubMgtCmFilterUpDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtCmFilterUpDefault_Type.__name__ = "Integer32"
_DocsSubMgtCmFilterUpDefault_Object = MibScalar
docsSubMgtCmFilterUpDefault = _DocsSubMgtCmFilterUpDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 12),
    _DocsSubMgtCmFilterUpDefault_Type()
)
docsSubMgtCmFilterUpDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterUpDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtCmFilterUpDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtCmFilterUpstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtPsFilterDownDefault_Type(Integer32):
    """Custom type docsSubMgtPsFilterDownDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtPsFilterDownDefault_Type.__name__ = "Integer32"
_DocsSubMgtPsFilterDownDefault_Object = MibScalar
docsSubMgtPsFilterDownDefault = _DocsSubMgtPsFilterDownDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 13),
    _DocsSubMgtPsFilterDownDefault_Type()
)
docsSubMgtPsFilterDownDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterDownDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterDownDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtPsFilterDownstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtPsFilterUpDefault_Type(Integer32):
    """Custom type docsSubMgtPsFilterUpDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtPsFilterUpDefault_Type.__name__ = "Integer32"
_DocsSubMgtPsFilterUpDefault_Object = MibScalar
docsSubMgtPsFilterUpDefault = _DocsSubMgtPsFilterUpDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 14),
    _DocsSubMgtPsFilterUpDefault_Type()
)
docsSubMgtPsFilterUpDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterUpDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtPsFilterUpDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtPsFilterUpstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtMtaFilterDownDefault_Type(Integer32):
    """Custom type docsSubMgtMtaFilterDownDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtMtaFilterDownDefault_Type.__name__ = "Integer32"
_DocsSubMgtMtaFilterDownDefault_Object = MibScalar
docsSubMgtMtaFilterDownDefault = _DocsSubMgtMtaFilterDownDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 15),
    _DocsSubMgtMtaFilterDownDefault_Type()
)
docsSubMgtMtaFilterDownDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterDownDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterDownDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtMtaFilterDownstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtMtaFilterUpDefault_Type(Integer32):
    """Custom type docsSubMgtMtaFilterUpDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtMtaFilterUpDefault_Type.__name__ = "Integer32"
_DocsSubMgtMtaFilterUpDefault_Object = MibScalar
docsSubMgtMtaFilterUpDefault = _DocsSubMgtMtaFilterUpDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 16),
    _DocsSubMgtMtaFilterUpDefault_Type()
)
docsSubMgtMtaFilterUpDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterUpDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtMtaFilterUpDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtMtaFilterUpstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtStbFilterDownDefault_Type(Integer32):
    """Custom type docsSubMgtStbFilterDownDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtStbFilterDownDefault_Type.__name__ = "Integer32"
_DocsSubMgtStbFilterDownDefault_Object = MibScalar
docsSubMgtStbFilterDownDefault = _DocsSubMgtStbFilterDownDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 17),
    _DocsSubMgtStbFilterDownDefault_Type()
)
docsSubMgtStbFilterDownDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterDownDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterDownDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtStbFilterDownstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")


class _DocsSubMgtStbFilterUpDefault_Type(Integer32):
    """Custom type docsSubMgtStbFilterUpDefault based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_DocsSubMgtStbFilterUpDefault_Type.__name__ = "Integer32"
_DocsSubMgtStbFilterUpDefault_Object = MibScalar
docsSubMgtStbFilterUpDefault = _DocsSubMgtStbFilterUpDefault_Object(
    (1, 3, 6, 1, 3, 83, 4, 1, 18),
    _DocsSubMgtStbFilterUpDefault_Type()
)
docsSubMgtStbFilterUpDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterUpDefault.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtStbFilterUpDefault.setDescription("Upon a row creation in docsSubMgtCmFilterTable, docsSubMgtStbFilterUpstream is set to this value if no provisioning object is present to override it. This object is persistent across CMTS reboots. Upon initial CMTS initialization, this defaults to 0.")
_DocsSubMgtNotification_ObjectIdentity = ObjectIdentity
docsSubMgtNotification = _DocsSubMgtNotification_ObjectIdentity(
    (1, 3, 6, 1, 3, 83, 4, 2)
)
_DocsSubMgtConformance_ObjectIdentity = ObjectIdentity
docsSubMgtConformance = _DocsSubMgtConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 83, 4, 3)
)
_DocsSubMgtCompliances_ObjectIdentity = ObjectIdentity
docsSubMgtCompliances = _DocsSubMgtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 83, 4, 3, 1)
)
_DocsSubMgtGroups_ObjectIdentity = ObjectIdentity
docsSubMgtGroups = _DocsSubMgtGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 83, 4, 3, 2)
)
docsIfCmtsCmStatusEntry.registerAugmentions(
    ("DOCS-SUBMGT-MIB",
     "docsSubMgtCpeControlEntry")
)
docsSubMgtCpeControlEntry.setIndexNames(*docsIfCmtsCmStatusEntry.getIndexNames())
docsIfCmtsCmStatusEntry.registerAugmentions(
    ("DOCS-SUBMGT-MIB",
     "docsSubMgtCmFilterEntry")
)
docsSubMgtCmFilterEntry.setIndexNames(*docsIfCmtsCmStatusEntry.getIndexNames())

# Managed Objects groups

docsSubMgtGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 83, 4, 3, 2, 1)
)
docsSubMgtGroup.setObjects(
      *(("DOCS-SUBMGT-MIB", "docsSubMgtCpeControlMaxCpeIp"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeControlActive"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeControlLearnable"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeControlReset"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeMaxIpDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeActiveDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeLearnableDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeIpAddr"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeIpLearned"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCpeType"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterSrcAddr"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterSrcMask"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterDstAddr"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterDstMask"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterUlp"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterTosValue"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterTosMask"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterAction"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterMatches"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPktFilterStatus"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtTcpUdpSrcPort"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtTcpUdpDstPort"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtTcpFlagValues"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtTcpFlagMask"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtTcpUdpStatus"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtSubFilterDownstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtSubFilterUpstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCmFilterDownstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCmFilterUpstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPsFilterDownstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPsFilterUpstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtMtaFilterDownstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtMtaFilterUpstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtStbFilterDownstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtStbFilterUpstream"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtSubFilterDownDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtSubFilterUpDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCmFilterDownDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtCmFilterUpDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPsFilterDownDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtPsFilterUpDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtMtaFilterDownDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtMtaFilterUpDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtStbFilterDownDefault"),
        ("DOCS-SUBMGT-MIB", "docsSubMgtStbFilterUpDefault"))
)
if mibBuilder.loadTexts:
    docsSubMgtGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsSubMgtGroup.setDescription("The objects use to managed host-based cable modems via a set of CMTS enforced controls.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsSubMgtBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 83, 4, 3, 1, 1)
)
docsSubMgtBasicCompliance.setObjects(
    ("DOCS-SUBMGT-MIB", "docsSubMgtGroup")
)
if mibBuilder.loadTexts:
    docsSubMgtBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsSubMgtBasicCompliance.setDescription("The compliance statement for CMTS devices that implement CMTS centric subscriber management.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-SUBMGT-MIB",
    **{"IpV4orV6Addr": IpV4orV6Addr,
       "docsSubMgt": docsSubMgt,
       "docsSubMgtObjects": docsSubMgtObjects,
       "docsSubMgtCpeControlTable": docsSubMgtCpeControlTable,
       "docsSubMgtCpeControlEntry": docsSubMgtCpeControlEntry,
       "docsSubMgtCpeControlMaxCpeIp": docsSubMgtCpeControlMaxCpeIp,
       "docsSubMgtCpeControlActive": docsSubMgtCpeControlActive,
       "docsSubMgtCpeControlLearnable": docsSubMgtCpeControlLearnable,
       "docsSubMgtCpeControlReset": docsSubMgtCpeControlReset,
       "docsSubMgtCpeMaxIpDefault": docsSubMgtCpeMaxIpDefault,
       "docsSubMgtCpeActiveDefault": docsSubMgtCpeActiveDefault,
       "docsSubMgtCpeLearnableDefault": docsSubMgtCpeLearnableDefault,
       "docsSubMgtCpeIpTable": docsSubMgtCpeIpTable,
       "docsSubMgtCpeIpEntry": docsSubMgtCpeIpEntry,
       "docsSubMgtCpeIpIndex": docsSubMgtCpeIpIndex,
       "docsSubMgtCpeIpAddr": docsSubMgtCpeIpAddr,
       "docsSubMgtCpeIpLearned": docsSubMgtCpeIpLearned,
       "docsSubMgtCpeType": docsSubMgtCpeType,
       "docsSubMgtPktFilterTable": docsSubMgtPktFilterTable,
       "docsSubMgtPktFilterEntry": docsSubMgtPktFilterEntry,
       "docsSubMgtPktFilterGroup": docsSubMgtPktFilterGroup,
       "docsSubMgtPktFilterIndex": docsSubMgtPktFilterIndex,
       "docsSubMgtPktFilterSrcAddr": docsSubMgtPktFilterSrcAddr,
       "docsSubMgtPktFilterSrcMask": docsSubMgtPktFilterSrcMask,
       "docsSubMgtPktFilterDstAddr": docsSubMgtPktFilterDstAddr,
       "docsSubMgtPktFilterDstMask": docsSubMgtPktFilterDstMask,
       "docsSubMgtPktFilterUlp": docsSubMgtPktFilterUlp,
       "docsSubMgtPktFilterTosValue": docsSubMgtPktFilterTosValue,
       "docsSubMgtPktFilterTosMask": docsSubMgtPktFilterTosMask,
       "docsSubMgtPktFilterAction": docsSubMgtPktFilterAction,
       "docsSubMgtPktFilterMatches": docsSubMgtPktFilterMatches,
       "docsSubMgtPktFilterStatus": docsSubMgtPktFilterStatus,
       "docsSubMgtTcpUdpFilterTable": docsSubMgtTcpUdpFilterTable,
       "docsSubMgtTcpUdpFilterEntry": docsSubMgtTcpUdpFilterEntry,
       "docsSubMgtTcpUdpSrcPort": docsSubMgtTcpUdpSrcPort,
       "docsSubMgtTcpUdpDstPort": docsSubMgtTcpUdpDstPort,
       "docsSubMgtTcpFlagValues": docsSubMgtTcpFlagValues,
       "docsSubMgtTcpFlagMask": docsSubMgtTcpFlagMask,
       "docsSubMgtTcpUdpStatus": docsSubMgtTcpUdpStatus,
       "docsSubMgtCmFilterTable": docsSubMgtCmFilterTable,
       "docsSubMgtCmFilterEntry": docsSubMgtCmFilterEntry,
       "docsSubMgtSubFilterDownstream": docsSubMgtSubFilterDownstream,
       "docsSubMgtSubFilterUpstream": docsSubMgtSubFilterUpstream,
       "docsSubMgtCmFilterDownstream": docsSubMgtCmFilterDownstream,
       "docsSubMgtCmFilterUpstream": docsSubMgtCmFilterUpstream,
       "docsSubMgtPsFilterDownstream": docsSubMgtPsFilterDownstream,
       "docsSubMgtPsFilterUpstream": docsSubMgtPsFilterUpstream,
       "docsSubMgtMtaFilterDownstream": docsSubMgtMtaFilterDownstream,
       "docsSubMgtMtaFilterUpstream": docsSubMgtMtaFilterUpstream,
       "docsSubMgtStbFilterDownstream": docsSubMgtStbFilterDownstream,
       "docsSubMgtStbFilterUpstream": docsSubMgtStbFilterUpstream,
       "docsSubMgtSubFilterDownDefault": docsSubMgtSubFilterDownDefault,
       "docsSubMgtSubFilterUpDefault": docsSubMgtSubFilterUpDefault,
       "docsSubMgtCmFilterDownDefault": docsSubMgtCmFilterDownDefault,
       "docsSubMgtCmFilterUpDefault": docsSubMgtCmFilterUpDefault,
       "docsSubMgtPsFilterDownDefault": docsSubMgtPsFilterDownDefault,
       "docsSubMgtPsFilterUpDefault": docsSubMgtPsFilterUpDefault,
       "docsSubMgtMtaFilterDownDefault": docsSubMgtMtaFilterDownDefault,
       "docsSubMgtMtaFilterUpDefault": docsSubMgtMtaFilterUpDefault,
       "docsSubMgtStbFilterDownDefault": docsSubMgtStbFilterDownDefault,
       "docsSubMgtStbFilterUpDefault": docsSubMgtStbFilterUpDefault,
       "docsSubMgtNotification": docsSubMgtNotification,
       "docsSubMgtConformance": docsSubMgtConformance,
       "docsSubMgtCompliances": docsSubMgtCompliances,
       "docsSubMgtBasicCompliance": docsSubMgtBasicCompliance,
       "docsSubMgtGroups": docsSubMgtGroups,
       "docsSubMgtGroup": docsSubMgtGroup}
)
