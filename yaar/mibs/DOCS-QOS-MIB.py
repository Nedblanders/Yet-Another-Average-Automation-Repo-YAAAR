# SNMP MIB module (DOCS-QOS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-QOS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:26:14 2026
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

(docsIfMib,) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "docsIfMib")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

docsQosMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 7)
)
if mibBuilder.loadTexts:
    docsQosMIB.setRevisions(
        ("2001-11-09 00:00",)
    )
if mibBuilder.loadTexts:
    docsQosMIB.setLastUpdated("200111090000Z")
if mibBuilder.loadTexts:
    docsQosMIB.setOrganization("IETF IPCDN Working Group")
if mibBuilder.loadTexts:
    docsQosMIB.setContactInfo(" Co-Author: Michael Patrick Postal: Motorola ISG 20 Cabot Blvd, MS M4-30 Mansfield, MA 02048-1193 U.S.A. Phone: +1 508 261 5707 E-mail: michael.patrick@motorola.com Co-Author: William Murwin Postal: Motorola BCS 20 Cabot Blvd, MS M4-25 Mansfield, MA 02048-1193 U.S.A. Phone: +1 508 261 5578 E-mail: w.murwin@motorola.com")
if mibBuilder.loadTexts:
    docsQosMIB.setDescription("This is the management information for Quality Of Service (QOS) for DOCSIS 1.1.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IfDirection(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("downstream", 1),
          ("upstream", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates a direction on an RF MAC interface. The value downstream(1) is from Cable Modem Termination System to Cable Modem. The value upstream(2) is from Cable Modem to Cable Modem Termination System."


class BitRate(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "The rate of traffic in unit of bits per second. Used to specify traffic rate for QOS."


class SchedulingType(TextualConvention, Integer32):
    status = "current"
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
        *(("undefined", 1),
          ("bestEffort", 2),
          ("nonRealTimePollingService", 3),
          ("realTimePollingService", 4),
          ("unsolictedGrantServiceWithAD", 5),
          ("unsolictedGrantService", 6))
    )

    if mibBuilder.loadTexts:
        description = "The scheduling service provided by a CMTS for an upstream service flow. If the parameter is omitted from an upstream QOS Parameter Set, this object takes the value of bestEffort (2). This parameter must be reported as undefined (1) for downstream QOS Parameter Sets."


# MIB Managed Objects in the order of their OIDs

_DocsQosMIBObjects_ObjectIdentity = ObjectIdentity
docsQosMIBObjects = _DocsQosMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1)
)
_DocsQosPktClassTable_Object = MibTable
docsQosPktClassTable = _DocsQosPktClassTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1)
)
if mibBuilder.loadTexts:
    docsQosPktClassTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassTable.setDescription("This table describes the packet classification configured on the CM or CMTS. The model is that a packet either received as input from an interface or transmitted for output on an interface may be compared against an ordered list of rules pertaining to the packet contents. Each rule is a row of this table. A matching rule provides a service flow id to to which the packet is classified. All rules need to match for a packet to match a classifier. The objects in this row correspond to a set of Classifier Encoding parameters in a DOCSIS MAC management message. The docsQosPktClassBitMap indicates which particular parameters were present in the classifier as signalled in the DOCSIS message. If the referenced parameter was not present in the signalled DOCSIS 1.1 Classifier, the corresponding object in this row reports a value as specified in the DESCRIPTION section. ")
_DocsQosPktClassEntry_Object = MibTableRow
docsQosPktClassEntry = _DocsQosPktClassEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1)
)
docsQosPktClassEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowId"),
    (0, "DOCS-QOS-MIB", "docsQosPktClassId"),
)
if mibBuilder.loadTexts:
    docsQosPktClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassEntry.setDescription("An entry in this table provides a single packet classifier rule. The index ifIndex is an ifType of docsCableMaclayer(127).")


class _DocsQosPktClassId_Type(Integer32):
    """Custom type docsQosPktClassId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsQosPktClassId_Type.__name__ = "Integer32"
_DocsQosPktClassId_Object = MibTableColumn
docsQosPktClassId = _DocsQosPktClassId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 1),
    _DocsQosPktClassId_Type()
)
docsQosPktClassId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosPktClassId.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassId.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.3.2")
if mibBuilder.loadTexts:
    docsQosPktClassId.setDescription("Index assigned to packet classifier entry by the CMTS which is unique per service flow.")
_DocsQosPktClassDirection_Type = IfDirection
_DocsQosPktClassDirection_Object = MibTableColumn
docsQosPktClassDirection = _DocsQosPktClassDirection_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 2),
    _DocsQosPktClassDirection_Type()
)
docsQosPktClassDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassDirection.setDescription("Indicates the direction to which the classifier is applied.")


class _DocsQosPktClassPriority_Type(Integer32):
    """Custom type docsQosPktClassPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsQosPktClassPriority_Type.__name__ = "Integer32"
_DocsQosPktClassPriority_Object = MibTableColumn
docsQosPktClassPriority = _DocsQosPktClassPriority_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 3),
    _DocsQosPktClassPriority_Type()
)
docsQosPktClassPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassPriority.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.3.5")
if mibBuilder.loadTexts:
    docsQosPktClassPriority.setDescription("The value specifies the order of evaluation of the classifiers. The higher the value the higher the priority. The value of 0 is used as default in provisioned service flows classifiers. The default value of 64 is used for dynamic service flow classifiers. If the referenced parameter is not present in a classifier, this object reports the default value as defined above.")


class _DocsQosPktClassIpTosLow_Type(OctetString):
    """Custom type docsQosPktClassIpTosLow based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosPktClassIpTosLow_Type.__name__ = "OctetString"
_DocsQosPktClassIpTosLow_Object = MibTableColumn
docsQosPktClassIpTosLow = _DocsQosPktClassIpTosLow_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 4),
    _DocsQosPktClassIpTosLow_Type()
)
docsQosPktClassIpTosLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosLow.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosLow.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.1")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosLow.setDescription("The low value of a range of TOS byte values. If the referenced parameter is not present in a classifier, this object reports the value of 0.")


class _DocsQosPktClassIpTosHigh_Type(OctetString):
    """Custom type docsQosPktClassIpTosHigh based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosPktClassIpTosHigh_Type.__name__ = "OctetString"
_DocsQosPktClassIpTosHigh_Object = MibTableColumn
docsQosPktClassIpTosHigh = _DocsQosPktClassIpTosHigh_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 5),
    _DocsQosPktClassIpTosHigh_Type()
)
docsQosPktClassIpTosHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosHigh.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosHigh.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.1")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosHigh.setDescription("The 8-bit high value of a range of TOS byte values. If the referenced parameter is not present in a classifier, this object reports the value of 0.")


class _DocsQosPktClassIpTosMask_Type(OctetString):
    """Custom type docsQosPktClassIpTosMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosPktClassIpTosMask_Type.__name__ = "OctetString"
_DocsQosPktClassIpTosMask_Object = MibTableColumn
docsQosPktClassIpTosMask = _DocsQosPktClassIpTosMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 6),
    _DocsQosPktClassIpTosMask_Type()
)
docsQosPktClassIpTosMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.1")
if mibBuilder.loadTexts:
    docsQosPktClassIpTosMask.setDescription("The mask value is bitwise ANDed with TOS byte in an IP packet and this value is used check range checking of TosLow and TosHigh. If the referenced parameter is not present in a classifier, this object reports the value of 0.")


class _DocsQosPktClassIpProtocol_Type(Integer32):
    """Custom type docsQosPktClassIpProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 258),
    )


_DocsQosPktClassIpProtocol_Type.__name__ = "Integer32"
_DocsQosPktClassIpProtocol_Object = MibTableColumn
docsQosPktClassIpProtocol = _DocsQosPktClassIpProtocol_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 7),
    _DocsQosPktClassIpProtocol_Type()
)
docsQosPktClassIpProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpProtocol.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassIpProtocol.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.2")
if mibBuilder.loadTexts:
    docsQosPktClassIpProtocol.setDescription("This object indicates the value of the IP Protocol field required for IP packets to match this rule. The value 256 matches traffic with any IP Protocol value. The value 257 by convention matches both TCP and UDP. If the referenced parameter is not present in a classifier, this object reports the value of 258.")
_DocsQosPktClassIpSourceAddr_Type = IpAddress
_DocsQosPktClassIpSourceAddr_Object = MibTableColumn
docsQosPktClassIpSourceAddr = _DocsQosPktClassIpSourceAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 8),
    _DocsQosPktClassIpSourceAddr_Type()
)
docsQosPktClassIpSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpSourceAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsQosPktClassIpSourceAddr.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.3")
if mibBuilder.loadTexts:
    docsQosPktClassIpSourceAddr.setDescription("This object is deprecated in favor of the object pair docsQosPktClassInetSourceAddrType and docsQosPktClassInetSourceAddr. Agents that choose to implement this object MUST report an address that matches docsQosPktClassInetSourceAddr object as long as docsQosPktClassInetSourceAddrType is ipv4(1). Otherwise, the value of this object shall be 0.0.0.0.")
_DocsQosPktClassIpSourceMask_Type = IpAddress
_DocsQosPktClassIpSourceMask_Object = MibTableColumn
docsQosPktClassIpSourceMask = _DocsQosPktClassIpSourceMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 9),
    _DocsQosPktClassIpSourceMask_Type()
)
docsQosPktClassIpSourceMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpSourceMask.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsQosPktClassIpSourceMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.4")
if mibBuilder.loadTexts:
    docsQosPktClassIpSourceMask.setDescription("This object is deprecated in favor of the object pair docsQosPktClassInetSourceMaskType and docsQosPktClassInetSourceMask. Agents that choose to implement this object MUST report an address that matches docsQosPktClassInetSourceMask object as long as docsQosPktClassInetSourceMaskType is ipv4(1). Otherwise, the value of this object shall be 255.255.255.255. SNMP mangers should note that agent implementation of previous versions of this MIB report 0.0.0.0 as the value when the reference parameter is not present, rather than 255.255.255.255.")
_DocsQosPktClassIpDestAddr_Type = IpAddress
_DocsQosPktClassIpDestAddr_Object = MibTableColumn
docsQosPktClassIpDestAddr = _DocsQosPktClassIpDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 10),
    _DocsQosPktClassIpDestAddr_Type()
)
docsQosPktClassIpDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpDestAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsQosPktClassIpDestAddr.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.5")
if mibBuilder.loadTexts:
    docsQosPktClassIpDestAddr.setDescription("This object is deprecated in favor of the object pair docsQosPktClassInetDestAddrType and docsQosPktClassInetDestAddr. Agents that choose to implement this object MUST report an address that matches docsQosPktClassInetDestAddr object as long as docsQosPktClassInetDestAddrType is ipv4(1). Otherwise, the value of this object shall be 0.0.0.0.")
_DocsQosPktClassIpDestMask_Type = IpAddress
_DocsQosPktClassIpDestMask_Object = MibTableColumn
docsQosPktClassIpDestMask = _DocsQosPktClassIpDestMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 11),
    _DocsQosPktClassIpDestMask_Type()
)
docsQosPktClassIpDestMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassIpDestMask.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsQosPktClassIpDestMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.6")
if mibBuilder.loadTexts:
    docsQosPktClassIpDestMask.setDescription("This object is deprecated in favor of the object pair docsQosPktClassInetDestMaskType and docsQosPktClassInetDestMask. Agents that choose to implement this object MUST report an address that matches docsQosPktClassInetDestMask object as long as docsQosPktClassInetDestMaskType is ipv4(1). Otherwise, the value of this object shall be 255.255.255.255. SNMP mangers should note that agent implementation of previous versions of this MIB report 0.0.0.0 as the value when the reference parameter is not present, rather than 255.255.255.255.")


class _DocsQosPktClassSourcePortStart_Type(Integer32):
    """Custom type docsQosPktClassSourcePortStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosPktClassSourcePortStart_Type.__name__ = "Integer32"
_DocsQosPktClassSourcePortStart_Object = MibTableColumn
docsQosPktClassSourcePortStart = _DocsQosPktClassSourcePortStart_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 12),
    _DocsQosPktClassSourcePortStart_Type()
)
docsQosPktClassSourcePortStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassSourcePortStart.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassSourcePortStart.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.7")
if mibBuilder.loadTexts:
    docsQosPktClassSourcePortStart.setDescription("This object specifies the low end inclusive range of TCP/UDP source port numbers to which a packet is compared. This object is irrelevant for non-TCP/UDP IP packets. If the referenced parameter is not present in a classifier, this object reports the value of 0.")


class _DocsQosPktClassSourcePortEnd_Type(Integer32):
    """Custom type docsQosPktClassSourcePortEnd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosPktClassSourcePortEnd_Type.__name__ = "Integer32"
_DocsQosPktClassSourcePortEnd_Object = MibTableColumn
docsQosPktClassSourcePortEnd = _DocsQosPktClassSourcePortEnd_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 13),
    _DocsQosPktClassSourcePortEnd_Type()
)
docsQosPktClassSourcePortEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassSourcePortEnd.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassSourcePortEnd.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.8")
if mibBuilder.loadTexts:
    docsQosPktClassSourcePortEnd.setDescription("This object specifies the high end inclusive range of TCP/UDP source port numbers to which a packet is compared. This object is irrelevant for non-TCP/UDP IP packets. If the referenced parameter is not present in a classifier, this object reports the value of 65535.")


class _DocsQosPktClassDestPortStart_Type(Integer32):
    """Custom type docsQosPktClassDestPortStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosPktClassDestPortStart_Type.__name__ = "Integer32"
_DocsQosPktClassDestPortStart_Object = MibTableColumn
docsQosPktClassDestPortStart = _DocsQosPktClassDestPortStart_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 14),
    _DocsQosPktClassDestPortStart_Type()
)
docsQosPktClassDestPortStart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassDestPortStart.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassDestPortStart.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.9")
if mibBuilder.loadTexts:
    docsQosPktClassDestPortStart.setDescription("This object specifies the low end inclusive range of TCP/UDP destination port numbers to which a packet is compared. If the referenced parameter is not present in a classifier, this object reports the value of 0.")


class _DocsQosPktClassDestPortEnd_Type(Integer32):
    """Custom type docsQosPktClassDestPortEnd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosPktClassDestPortEnd_Type.__name__ = "Integer32"
_DocsQosPktClassDestPortEnd_Object = MibTableColumn
docsQosPktClassDestPortEnd = _DocsQosPktClassDestPortEnd_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 15),
    _DocsQosPktClassDestPortEnd_Type()
)
docsQosPktClassDestPortEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassDestPortEnd.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassDestPortEnd.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.10")
if mibBuilder.loadTexts:
    docsQosPktClassDestPortEnd.setDescription("This object specifies the high end inclusive range of TCP/UDP destination port numbers to which a packet is compared. If the referenced parameter is not present in a classifier, this object reports the value of 65535.")
_DocsQosPktClassDestMacAddr_Type = MacAddress
_DocsQosPktClassDestMacAddr_Object = MibTableColumn
docsQosPktClassDestMacAddr = _DocsQosPktClassDestMacAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 16),
    _DocsQosPktClassDestMacAddr_Type()
)
docsQosPktClassDestMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassDestMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassDestMacAddr.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.6.1")
if mibBuilder.loadTexts:
    docsQosPktClassDestMacAddr.setDescription("An Ethernet packet matches an entry when its destination MAC address bitwise ANDed with docsQosPktClassDestMacMask equals the value of docsQosPktClassDestMacAddr. If the referenced parameter is not present in a classifier, this object reports the value of '000000000000'H. ")
_DocsQosPktClassDestMacMask_Type = MacAddress
_DocsQosPktClassDestMacMask_Object = MibTableColumn
docsQosPktClassDestMacMask = _DocsQosPktClassDestMacMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 17),
    _DocsQosPktClassDestMacMask_Type()
)
docsQosPktClassDestMacMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassDestMacMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassDestMacMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.6.1")
if mibBuilder.loadTexts:
    docsQosPktClassDestMacMask.setDescription("An Ethernet packet matches an entry when its destination MAC address bitwise ANDed with docsQosPktClassDestMacMask equals the value of docsQosPktClassDestMacAddr. If the referenced parameter is not present in a classifier, this object reports the value of '000000000000'H. ")
_DocsQosPktClassSourceMacAddr_Type = MacAddress
_DocsQosPktClassSourceMacAddr_Object = MibTableColumn
docsQosPktClassSourceMacAddr = _DocsQosPktClassSourceMacAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 18),
    _DocsQosPktClassSourceMacAddr_Type()
)
docsQosPktClassSourceMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassSourceMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassSourceMacAddr.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.6.2")
if mibBuilder.loadTexts:
    docsQosPktClassSourceMacAddr.setDescription("An Ethernet packet matches this entry when its source MAC address equals the value of this object. If the referenced parameter is not present in a classifier, this object reports the value of 'FFFFFFFFFFFF'H. ")


class _DocsQosPktClassEnetProtocolType_Type(Integer32):
    """Custom type docsQosPktClassEnetProtocolType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("ethertype", 1),
          ("dsap", 2),
          ("mac", 3),
          ("all", 4))
    )


_DocsQosPktClassEnetProtocolType_Type.__name__ = "Integer32"
_DocsQosPktClassEnetProtocolType_Object = MibTableColumn
docsQosPktClassEnetProtocolType = _DocsQosPktClassEnetProtocolType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 19),
    _DocsQosPktClassEnetProtocolType_Type()
)
docsQosPktClassEnetProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassEnetProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassEnetProtocolType.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.6.3")
if mibBuilder.loadTexts:
    docsQosPktClassEnetProtocolType.setDescription("This object indicates the format of the layer 3 protocol id in the Ethernet packet. A value of none(0) means that the rule does not use the layer 3 protocol type as a matching criteria. A value of ethertype(1) means that the rule applies only to frames which contains an EtherType value. Ethertype values are contained in packets using the Dec-Intel-Xerox (DIX) encapsulation or the RFC1042 Sub-Network Access Protocol (SNAP) encapsulation formats. A value of dsap(2) means that the rule applies only to frames using the IEEE802.3 encapsulation format with a Destination Service Access Point (DSAP) other than 0xAA (which is reserved for SNAP). A value of mac(3) means that the rule applies only to MAC management messages for MAC management messages. A value of all(4) means that the rule matches all Ethernet packets. If the Ethernet frame contains an 802.1P/Q Tag header (i.e. EtherType 0x8100), this object applies to the embedded EtherType field within the 802.1P/Q header. If the referenced parameter is not present in a classifier, this object reports the value of 0. ")


class _DocsQosPktClassEnetProtocol_Type(Integer32):
    """Custom type docsQosPktClassEnetProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosPktClassEnetProtocol_Type.__name__ = "Integer32"
_DocsQosPktClassEnetProtocol_Object = MibTableColumn
docsQosPktClassEnetProtocol = _DocsQosPktClassEnetProtocol_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 20),
    _DocsQosPktClassEnetProtocol_Type()
)
docsQosPktClassEnetProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassEnetProtocol.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassEnetProtocol.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.6.3")
if mibBuilder.loadTexts:
    docsQosPktClassEnetProtocol.setDescription("If docsQosEthPktClassProtocolType is none(0), this object is ignored when considering whether a packet matches the current rule. If dosQosPktClassEnetProtocolType is ethertype(1), this object gives the 16-bit value of the EtherType that the packet must match in order to match the rule. If docsQosPktClassEnetProtocolType is dsap(2), the lower 8 bits of this object's value must match the DSAP byte of the packet in order to match the rule. If docsQosPktClassEnetProtocolType is mac(3), the lower 8 bits of this object value represent a lower bound (inclusive) of MAC management message type codes matched, and the upper 8 bits of this object value represent the upper bound (inclusive) of matched MAC message type codes. Certain message type codes are excluded from matching, as specified in the reference. If the Ethernet frame contains an 802.1P/Q Tag header (i.e. EtherType 0x8100), this object applies to the embedded EtherType field within the 802.1P/Q header. If the referenced parameter is not present in the classifier, the value of this object is reported as 0. ")
_DocsQosPktClassUserPriApplies_Type = TruthValue
_DocsQosPktClassUserPriApplies_Object = MibTableColumn
docsQosPktClassUserPriApplies = _DocsQosPktClassUserPriApplies_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 21),
    _DocsQosPktClassUserPriApplies_Type()
)
docsQosPktClassUserPriApplies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriApplies.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriApplies.setDescription("This object is obsolete.")


class _DocsQosPktClassUserPriLow_Type(Integer32):
    """Custom type docsQosPktClassUserPriLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsQosPktClassUserPriLow_Type.__name__ = "Integer32"
_DocsQosPktClassUserPriLow_Object = MibTableColumn
docsQosPktClassUserPriLow = _DocsQosPktClassUserPriLow_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 22),
    _DocsQosPktClassUserPriLow_Type()
)
docsQosPktClassUserPriLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriLow.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriLow.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.7.1")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriLow.setDescription("This object applies only to Ethernet frames using the 802.1P/Q tag header (indicated with EtherType 0x8100). Such frames include a 16-bit Tag that contains a 3 bit Priority field and a 12 bit VLAN number. Tagged Ethernet packets must have a 3-bit Priority field within the range of docsQosPktClassPriLow and docsQosPktClassPriHigh in order to match this rule. If the referenced parameter is not present in the classifier, the value of this object is reported as 0. ")


class _DocsQosPktClassUserPriHigh_Type(Integer32):
    """Custom type docsQosPktClassUserPriHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsQosPktClassUserPriHigh_Type.__name__ = "Integer32"
_DocsQosPktClassUserPriHigh_Object = MibTableColumn
docsQosPktClassUserPriHigh = _DocsQosPktClassUserPriHigh_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 23),
    _DocsQosPktClassUserPriHigh_Type()
)
docsQosPktClassUserPriHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriHigh.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriHigh.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.7.1")
if mibBuilder.loadTexts:
    docsQosPktClassUserPriHigh.setDescription("This object applies only to Ethernet frames using the 802.1P/Qtag header (indicated with EtherType 0x8100). Such frames include a 16-bit Tag that contains a 3 bit Priority field and a 12 bit VLAN number. Tagged Ethernet packets must have a 3-bit Priority field within the range of docsQosPktClassPriLow and docsQosPktClassPriHigh in order to match this rule. If the referenced parameter is not present in the classifier, the value of this object is reported as 7. ")


class _DocsQosPktClassVlanId_Type(Integer32):
    """Custom type docsQosPktClassVlanId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_DocsQosPktClassVlanId_Type.__name__ = "Integer32"
_DocsQosPktClassVlanId_Object = MibTableColumn
docsQosPktClassVlanId = _DocsQosPktClassVlanId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 24),
    _DocsQosPktClassVlanId_Type()
)
docsQosPktClassVlanId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassVlanId.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassVlanId.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.7.2")
if mibBuilder.loadTexts:
    docsQosPktClassVlanId.setDescription("This object applies only to Ethernet frames using the 802.1P/Q tag header. If this object's value is nonzero, tagged packets must have a VLAN Identifier that matches the value in order to match the rule. Only the least significant 12 bits of this object's value are valid. If the referenced parameter is not present in the classifier, the value of this object is reported as 0. ")


class _DocsQosPktClassState_Type(Integer32):
    """Custom type docsQosPktClassState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_DocsQosPktClassState_Type.__name__ = "Integer32"
_DocsQosPktClassState_Object = MibTableColumn
docsQosPktClassState = _DocsQosPktClassState_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 25),
    _DocsQosPktClassState_Type()
)
docsQosPktClassState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassState.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassState.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.3.6")
if mibBuilder.loadTexts:
    docsQosPktClassState.setDescription("This object indicates whether or not the classifier is enabled to classify packets to a Service Flow. If the referenced parameter is not present in the classifier, the value of this object is reported as active(1). ")
_DocsQosPktClassPkts_Type = Counter32
_DocsQosPktClassPkts_Object = MibTableColumn
docsQosPktClassPkts = _DocsQosPktClassPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 26),
    _DocsQosPktClassPkts_Type()
)
docsQosPktClassPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassPkts.setDescription("This object counts the number of packets that have been classified using this entry.")


class _DocsQosPktClassBitMap_Type(Bits):
    """Custom type docsQosPktClassBitMap based on Bits"""
    namedValues = NamedValues(
        *(("rulePriority", 0),
          ("activationState", 1),
          ("ipTos", 2),
          ("ipProtocol", 3),
          ("ipSourceAddr", 4),
          ("ipSourceMask", 5),
          ("ipDestAddr", 6),
          ("ipDestMask", 7),
          ("sourcePortStart", 8),
          ("sourcePortEnd", 9),
          ("destPortStart", 10),
          ("destPortEnd", 11),
          ("destMac", 12),
          ("sourceMac", 13),
          ("ethertype", 14),
          ("userPri", 15),
          ("vlanId", 16))
    )

_DocsQosPktClassBitMap_Type.__name__ = "Bits"
_DocsQosPktClassBitMap_Object = MibTableColumn
docsQosPktClassBitMap = _DocsQosPktClassBitMap_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 27),
    _DocsQosPktClassBitMap_Type()
)
docsQosPktClassBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassBitMap.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassBitMap.setDescription("This object indicates which parameter encodings were actually present in the DOCSIS packet classifier encoding signaled in the DOCSIS message that created or modified the classifier. Note that Dynamic Service Change messages have replace semantics, so that all non-default parameters must be present whether the classifier is being created or changed. A bit of of this object is set to 1 if the parameter indicated by the comment was present in the classifier encoding, and 0 otherwise. Note that BITS are encoded most significant bit first, so that if e.g. bits 6 and 7 are set, this object is encoded as the octet string '030000'H. ")
_DocsQosPktClassInetSourceAddrType_Type = InetAddressType
_DocsQosPktClassInetSourceAddrType_Object = MibTableColumn
docsQosPktClassInetSourceAddrType = _DocsQosPktClassInetSourceAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 28),
    _DocsQosPktClassInetSourceAddrType_Type()
)
docsQosPktClassInetSourceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceAddrType.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.3")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceAddrType.setDescription("The type of the internet address for docsQosPktClassInetSourceAddr. This type must be the same as the docsQosPktClassInetSourceMaskType. If the referenced parameter is not present in a classifier, this object reports the value of ipv4(1).")
_DocsQosPktClassInetSourceAddr_Type = InetAddress
_DocsQosPktClassInetSourceAddr_Object = MibTableColumn
docsQosPktClassInetSourceAddr = _DocsQosPktClassInetSourceAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 29),
    _DocsQosPktClassInetSourceAddr_Type()
)
docsQosPktClassInetSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceAddr.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.3")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceAddr.setDescription("This object specifies the value of the IP Source Address required for packets to match this rule. An IP packet matches the rule when the packet ip source address bitwise ANDed with the docsQosPktClassInetSourceMask value equals the docsQosPktClassInetSourceAddr value. If the referenced parameter is not present in a classifier, this object reports the value of '00000000'H.")
_DocsQosPktClassInetSourceMaskType_Type = InetAddressType
_DocsQosPktClassInetSourceMaskType_Object = MibTableColumn
docsQosPktClassInetSourceMaskType = _DocsQosPktClassInetSourceMaskType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 30),
    _DocsQosPktClassInetSourceMaskType_Type()
)
docsQosPktClassInetSourceMaskType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceMaskType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceMaskType.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.4")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceMaskType.setDescription("The type of the internet address for docsQosPktClassInetSourceMask. This type must be the same as the docsQosPktClassInetSourceAddrType. If the referenced parameter is not present in a classifier, this object reports the value of ipv4(1).")
_DocsQosPktClassInetSourceMask_Type = InetAddress
_DocsQosPktClassInetSourceMask_Object = MibTableColumn
docsQosPktClassInetSourceMask = _DocsQosPktClassInetSourceMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 31),
    _DocsQosPktClassInetSourceMask_Type()
)
docsQosPktClassInetSourceMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.4")
if mibBuilder.loadTexts:
    docsQosPktClassInetSourceMask.setDescription("This object specifies which bits of a packet's IP Source Address that are compared to match this rule. An IP packet matches the rule when the packet source address bitwise ANDed with the docsQosPktClassInetSourceMask value equals the docsQosIpPktClassInetSourceAddr value. If the referenced parameter is not present in a classifier, this object reports the value of 'FFFFFFFF'H.")
_DocsQosPktClassInetDestAddrType_Type = InetAddressType
_DocsQosPktClassInetDestAddrType_Object = MibTableColumn
docsQosPktClassInetDestAddrType = _DocsQosPktClassInetDestAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 32),
    _DocsQosPktClassInetDestAddrType_Type()
)
docsQosPktClassInetDestAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestAddrType.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.5")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestAddrType.setDescription("The type of the internet address for docsQosPktClassInetDestAddr. This type must be the same as the docsQosPktClassInetDestMaskType. If the referenced parameter is not present in a classifier, this object reports the value of ipv4(1).")
_DocsQosPktClassInetDestAddr_Type = InetAddress
_DocsQosPktClassInetDestAddr_Object = MibTableColumn
docsQosPktClassInetDestAddr = _DocsQosPktClassInetDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 33),
    _DocsQosPktClassInetDestAddr_Type()
)
docsQosPktClassInetDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestAddr.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.5")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestAddr.setDescription("This object specifies the value of the IP Destination Address required for packets to match this rule. An IP packet matches the rule when the packet ip destination address bitwise ANDed with the docsQosPktClassInetDestMask value equals the docsQosPktClassInetDestAddr value. If the referenced parameter is not present in a classifier, this object reports the value of '00000000'H.")
_DocsQosPktClassInetDestMaskType_Type = InetAddressType
_DocsQosPktClassInetDestMaskType_Object = MibTableColumn
docsQosPktClassInetDestMaskType = _DocsQosPktClassInetDestMaskType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 34),
    _DocsQosPktClassInetDestMaskType_Type()
)
docsQosPktClassInetDestMaskType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestMaskType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestMaskType.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.6")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestMaskType.setDescription("The type of the internet address for docsQosPktClassInetDestMask. This type must be the same as the docsQosPktClassInetDestAddrType. If the referenced parameter is not present in a classifier, this object reports the value of ipv4(1).")
_DocsQosPktClassInetDestMask_Type = InetAddress
_DocsQosPktClassInetDestMask_Object = MibTableColumn
docsQosPktClassInetDestMask = _DocsQosPktClassInetDestMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 1, 1, 35),
    _DocsQosPktClassInetDestMask_Type()
)
docsQosPktClassInetDestMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.5.6")
if mibBuilder.loadTexts:
    docsQosPktClassInetDestMask.setDescription("This object specifies which bits of a packet's IP Destination Address that are compared to match this rule. An IP packet matches the rule when the packet destination address bitwise ANDed with the docsQosPktClassInetDestMask value equals the docsQosIpPktClassInetDestAddr value. If the referenced parameter is not present in a classifier, this object reports the value of 'FFFFFFFF'H.")
_DocsQosParamSetTable_Object = MibTable
docsQosParamSetTable = _DocsQosParamSetTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2)
)
if mibBuilder.loadTexts:
    docsQosParamSetTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetTable.setDescription("This table describes the set of DOCSIS 1.1 QOS parameters defined in a managed device. The ifIndex index specifies a DOCSIS MAC Domain. The docsQosServiceFlowId index specifies a particular Service Flow. The docsQosParamSetType index indicates whether the active, admitted, or provisioned QOS Parameter Set is being described by the row. Only the QOS Parameter Sets of Docsis 1.1 service flows are represented in this table. Docsis 1.0 QOS service profiles are not represented in this table. Each row corresponds to a DOCSIS QOS Parameter Set as signaled via DOCSIS MAC management messages. Each object in the row corresponds to one or part of one DOCSIS 1.1 Service Flow Encoding. The docsQosParamSetBitMap object in the row indicates which particular parameters were signalled in the original registration or dynamic service request message that created the QOS Parameter Set. In many cases, even if a QOS Parameter Set parameter was not signalled, the DOCSIS specification calls for a default value to be used. That default value is reported as the value of the corresponding object in this row. Many objects are not applicable depending on the service flow direction or upstream scheduling type. The object value reported in this case is specified in the DESCRIPTION clause. ")
_DocsQosParamSetEntry_Object = MibTableRow
docsQosParamSetEntry = _DocsQosParamSetEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1)
)
docsQosParamSetEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowId"),
    (0, "DOCS-QOS-MIB", "docsQosParamSetType"),
)
if mibBuilder.loadTexts:
    docsQosParamSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetEntry.setDescription("A unique set of QOS parameters.")
_DocsQosParamSetServiceClassName_Type = DisplayString
_DocsQosParamSetServiceClassName_Object = MibTableColumn
docsQosParamSetServiceClassName = _DocsQosParamSetServiceClassName_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 4),
    _DocsQosParamSetServiceClassName_Type()
)
docsQosParamSetServiceClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetServiceClassName.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    docsQosParamSetServiceClassName.setDescription("Refers to the Service Class Name that the parameter set values were derived. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is a zero length string. ")


class _DocsQosParamSetPriority_Type(Integer32):
    """Custom type docsQosParamSetPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsQosParamSetPriority_Type.__name__ = "Integer32"
_DocsQosParamSetPriority_Object = MibTableColumn
docsQosParamSetPriority = _DocsQosParamSetPriority_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 5),
    _DocsQosParamSetPriority_Type()
)
docsQosParamSetPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetPriority.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.1")
if mibBuilder.loadTexts:
    docsQosParamSetPriority.setDescription("The relative priority of a service flow. Higher numbers indicate higher priority. This priority should only be used to differentiate service flow with identical parameter sets. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, the reported value is 0. ")
_DocsQosParamSetMaxTrafficRate_Type = BitRate
_DocsQosParamSetMaxTrafficRate_Object = MibTableColumn
docsQosParamSetMaxTrafficRate = _DocsQosParamSetMaxTrafficRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 6),
    _DocsQosParamSetMaxTrafficRate_Type()
)
docsQosParamSetMaxTrafficRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetMaxTrafficRate.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetMaxTrafficRate.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.2")
if mibBuilder.loadTexts:
    docsQosParamSetMaxTrafficRate.setDescription("Maximum sustained traffic rate allowed for this service flow in bits/sec. Must count all MAC frame data PDU from the bytes following the MAC header HCS to the end of the CRC. The number of bytes forwarded is limited during any time interval. The value 0 means no maximum traffic rate is enforced. This object applies to both upstream and downstream service flows. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, it is reported as 0. ")
_DocsQosParamSetMaxTrafficBurst_Type = Unsigned32
_DocsQosParamSetMaxTrafficBurst_Object = MibTableColumn
docsQosParamSetMaxTrafficBurst = _DocsQosParamSetMaxTrafficBurst_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 7),
    _DocsQosParamSetMaxTrafficBurst_Type()
)
docsQosParamSetMaxTrafficBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetMaxTrafficBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetMaxTrafficBurst.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.3")
if mibBuilder.loadTexts:
    docsQosParamSetMaxTrafficBurst.setDescription("Specifies the token bucket size in bytes for this parameter set. The value is calculated from the byte following the MAC header HCS to the end of the CRC. This object is applied in conjunction with docsQosParamSetMaxTrafficRate to calculate maximum sustained traffic rate. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object for scheduling types bestEffort (2), nonRealTimePollingService(3), and realTimePollingService(4) is 1522. If this parameter is not applicable, it is reported as 0. ")
_DocsQosParamSetMinReservedRate_Type = BitRate
_DocsQosParamSetMinReservedRate_Object = MibTableColumn
docsQosParamSetMinReservedRate = _DocsQosParamSetMinReservedRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 8),
    _DocsQosParamSetMinReservedRate_Type()
)
docsQosParamSetMinReservedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetMinReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetMinReservedRate.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.4")
if mibBuilder.loadTexts:
    docsQosParamSetMinReservedRate.setDescription("Specifies the guaranteed minimum rate in bits/sec for this parameter set. The value is calculated from the byte following the MAC header HCS to the end of the CRC. The default value of 0 has the meaning that no bandwidth is reserved. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, it is reported as 0. ")


class _DocsQosParamSetMinReservedPkt_Type(Integer32):
    """Custom type docsQosParamSetMinReservedPkt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosParamSetMinReservedPkt_Type.__name__ = "Integer32"
_DocsQosParamSetMinReservedPkt_Object = MibTableColumn
docsQosParamSetMinReservedPkt = _DocsQosParamSetMinReservedPkt_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 9),
    _DocsQosParamSetMinReservedPkt_Type()
)
docsQosParamSetMinReservedPkt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetMinReservedPkt.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetMinReservedPkt.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.5")
if mibBuilder.loadTexts:
    docsQosParamSetMinReservedPkt.setDescription("Specifies an assumed minimum packet size in bytes for which the docsQosParamSetMinReservedRate will be provided. The value is calculated from the byte following the MAC header HCS to the end of the CRC. If the referenced parameter is omitted from a DOCSIS QOS parameter set, the default value is CMTS implementation dependent. In this case, the CMTS reports the default value it is using and the CM reports a value of 0. If the referenced parameter is not applicable to the direction or scheduling type of the service flow, both CMTS and CM report this object's value as 0. ")


class _DocsQosParamSetActiveTimeout_Type(Integer32):
    """Custom type docsQosParamSetActiveTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosParamSetActiveTimeout_Type.__name__ = "Integer32"
_DocsQosParamSetActiveTimeout_Object = MibTableColumn
docsQosParamSetActiveTimeout = _DocsQosParamSetActiveTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 10),
    _DocsQosParamSetActiveTimeout_Type()
)
docsQosParamSetActiveTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetActiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetActiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosParamSetActiveTimeout.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.6")
if mibBuilder.loadTexts:
    docsQosParamSetActiveTimeout.setDescription("Specifies the maximum duration in seconds that resources remain unused on an active service flow before CMTS signals that both active and admitted parameters set are null. The default value of 0 signifies an infinite amount of time. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. ")


class _DocsQosParamSetAdmittedTimeout_Type(Integer32):
    """Custom type docsQosParamSetAdmittedTimeout based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosParamSetAdmittedTimeout_Type.__name__ = "Integer32"
_DocsQosParamSetAdmittedTimeout_Object = MibTableColumn
docsQosParamSetAdmittedTimeout = _DocsQosParamSetAdmittedTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 11),
    _DocsQosParamSetAdmittedTimeout_Type()
)
docsQosParamSetAdmittedTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetAdmittedTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetAdmittedTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosParamSetAdmittedTimeout.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.5.7")
if mibBuilder.loadTexts:
    docsQosParamSetAdmittedTimeout.setDescription("Specifies the maximum duration in seconds that resources remain in admitted state before resources must be released. The value of 0 signifies an infinite amount of time. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 200. ")


class _DocsQosParamSetMaxConcatBurst_Type(Integer32):
    """Custom type docsQosParamSetMaxConcatBurst based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosParamSetMaxConcatBurst_Type.__name__ = "Integer32"
_DocsQosParamSetMaxConcatBurst_Object = MibTableColumn
docsQosParamSetMaxConcatBurst = _DocsQosParamSetMaxConcatBurst_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 12),
    _DocsQosParamSetMaxConcatBurst_Type()
)
docsQosParamSetMaxConcatBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetMaxConcatBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetMaxConcatBurst.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.1")
if mibBuilder.loadTexts:
    docsQosParamSetMaxConcatBurst.setDescription("Specifies the maximum concatenated burst in bytes which an upstream service flow is allowed. The value is calculated from the FC byte of the Concatenation MAC Header to the last CRC byte in of the last concatenated MAC frame, inclusive. The value of 0 specifies no maximum burst. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set, the default value of this object is 0. If the parameter is not applicable, this object's value is reported as 0. ")
_DocsQosParamSetSchedulingType_Type = SchedulingType
_DocsQosParamSetSchedulingType_Object = MibTableColumn
docsQosParamSetSchedulingType = _DocsQosParamSetSchedulingType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 13),
    _DocsQosParamSetSchedulingType_Type()
)
docsQosParamSetSchedulingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetSchedulingType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetSchedulingType.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.2")
if mibBuilder.loadTexts:
    docsQosParamSetSchedulingType.setDescription("Specifies the upstream scheduling service used for upstream service flow. If the referenced parameter is not present in the corresponding DOCSIS QOS Parameter Set of an upstream service flow, the default value of this object is bestEffort(2). For QOS parameter sets of downstream service flows, this object's value is reported as undefined(1). ")
_DocsQosParamSetNomPollInterval_Type = Unsigned32
_DocsQosParamSetNomPollInterval_Object = MibTableColumn
docsQosParamSetNomPollInterval = _DocsQosParamSetNomPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 15),
    _DocsQosParamSetNomPollInterval_Type()
)
docsQosParamSetNomPollInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetNomPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetNomPollInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosParamSetNomPollInterval.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.4")
if mibBuilder.loadTexts:
    docsQosParamSetNomPollInterval.setDescription("Specifies the nominal interval in microseconds between successive unicast request opportunities on an upstream service flow. This object applies only to upstream service flows with schedulingType of value nonRealTimePollingService(3), realTimePollingService(4), and unsolictedGrantServiceWithAD(5). The parameter is mandatory for realTimePollingService(4). If the parameter is omitted with nonRealTimePollingService(3), the CMTS uses an implementation dependent value. If the parameter is omitted with unsolictedGrantServiceWithAD(5), the CMTS uses as a default value the value of the Nominal Grant Interval parameter. In all cases, the CMTS reports the value it is using when the parameter is applicable. The CM reports the signaled parameter value if it was signaled, and 0 otherwise. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0. ")
_DocsQosParamSetTolPollJitter_Type = Unsigned32
_DocsQosParamSetTolPollJitter_Object = MibTableColumn
docsQosParamSetTolPollJitter = _DocsQosParamSetTolPollJitter_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 16),
    _DocsQosParamSetTolPollJitter_Type()
)
docsQosParamSetTolPollJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetTolPollJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetTolPollJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosParamSetTolPollJitter.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.5")
if mibBuilder.loadTexts:
    docsQosParamSetTolPollJitter.setDescription("Specifies the maximum amount of time in microseconds that the unicast request interval may be delayed from the nominal periodic schedule on an upstream service flow. This parameter is applicable only to upstream service flows with a Schedulingtype of realTimePollingService(4) or unsolictedGrantServiceWithAD(5). If the referenced parameter is applicable but not present in the corresponding DOCSIS QOS Parameter Set, the CMTS uses an implementation dependent value and reports the value it is using. The CM reports a value of 0 in this case. If the parameter is not applicable to the direction or upstream scheduling type of the service flow, both CMTS and CM report this object's value as 0. ")


class _DocsQosParamSetUnsolicitGrantSize_Type(Integer32):
    """Custom type docsQosParamSetUnsolicitGrantSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosParamSetUnsolicitGrantSize_Type.__name__ = "Integer32"
_DocsQosParamSetUnsolicitGrantSize_Object = MibTableColumn
docsQosParamSetUnsolicitGrantSize = _DocsQosParamSetUnsolicitGrantSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 17),
    _DocsQosParamSetUnsolicitGrantSize_Type()
)
docsQosParamSetUnsolicitGrantSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetUnsolicitGrantSize.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetUnsolicitGrantSize.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.6")
if mibBuilder.loadTexts:
    docsQosParamSetUnsolicitGrantSize.setDescription("Specifies the unsolicited grant size in bytes. The grant size includes the entire MAC frame data PDU from the Frame Control byte to end of the MAC frame. The referenced parameter is applicable only for upstream flows with a SchedulingType of of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0. ")
_DocsQosParamSetNomGrantInterval_Type = Unsigned32
_DocsQosParamSetNomGrantInterval_Object = MibTableColumn
docsQosParamSetNomGrantInterval = _DocsQosParamSetNomGrantInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 18),
    _DocsQosParamSetNomGrantInterval_Type()
)
docsQosParamSetNomGrantInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetNomGrantInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetNomGrantInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosParamSetNomGrantInterval.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.7")
if mibBuilder.loadTexts:
    docsQosParamSetNomGrantInterval.setDescription("Specifies the nominal interval in microseconds between successive data grant opportunities on an upstream service flow. The referenced parameter is applicable only for upstream flows with a SchedulingType of of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0. ")
_DocsQosParamSetTolGrantJitter_Type = Unsigned32
_DocsQosParamSetTolGrantJitter_Object = MibTableColumn
docsQosParamSetTolGrantJitter = _DocsQosParamSetTolGrantJitter_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 19),
    _DocsQosParamSetTolGrantJitter_Type()
)
docsQosParamSetTolGrantJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetTolGrantJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetTolGrantJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosParamSetTolGrantJitter.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.8")
if mibBuilder.loadTexts:
    docsQosParamSetTolGrantJitter.setDescription("Specifies the maximum amount of time in microseconds that the transmission opportunities may be delayed from the nominal periodic schedule. The referenced parameter is applicable only for upstream flows with a SchedulingType of of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0. ")


class _DocsQosParamSetGrantsPerInterval_Type(Integer32):
    """Custom type docsQosParamSetGrantsPerInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_DocsQosParamSetGrantsPerInterval_Type.__name__ = "Integer32"
_DocsQosParamSetGrantsPerInterval_Object = MibTableColumn
docsQosParamSetGrantsPerInterval = _DocsQosParamSetGrantsPerInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 20),
    _DocsQosParamSetGrantsPerInterval_Type()
)
docsQosParamSetGrantsPerInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetGrantsPerInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetGrantsPerInterval.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.9")
if mibBuilder.loadTexts:
    docsQosParamSetGrantsPerInterval.setDescription("Specifies the number of data grants per Nominal Grant Interval (docsQosParamSetNomGrantInterval). The referenced parameter is applicable only for upstream flows with a SchedulingType of of unsolicitedGrantServicewithAD(5) or unsolicitedGrantService(6), and is mandatory when applicable. Both CMTS and CM report the signaled value of the parameter in this case. If the referenced parameter is not applicable to the direction or scheduling type of the corresponding DOCSIS QOS Parameter Set, both CMTS and CM report this object's value as 0. ")


class _DocsQosParamSetTosAndMask_Type(OctetString):
    """Custom type docsQosParamSetTosAndMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosParamSetTosAndMask_Type.__name__ = "OctetString"
_DocsQosParamSetTosAndMask_Object = MibTableColumn
docsQosParamSetTosAndMask = _DocsQosParamSetTosAndMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 21),
    _DocsQosParamSetTosAndMask_Type()
)
docsQosParamSetTosAndMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetTosAndMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetTosAndMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.10")
if mibBuilder.loadTexts:
    docsQosParamSetTosAndMask.setDescription("Specifies the AND mask for IP TOS byte for overwriting IP packets TOS value. The IP packets TOS byte is bitwise ANDed with docsQosParamSetTosAndMask and result is bitwise ORed with docsQosParamSetTosORMask and result is written to IP packet TOS byte. A value of 'FF'H for docsQosParamSetTosAndMask and a value of '00'H for docsQosParamSetTosOrMask means that IP Packet TOS byte is not overwritten. Even though the this object is only enforced by the Cable Modem Termination System (CMTS), Cable Modems must report the value as signaled in the referenced parameter. This combination is reported if the referenced parameter is not present in a QOS Parameter Set.")


class _DocsQosParamSetTosOrMask_Type(OctetString):
    """Custom type docsQosParamSetTosOrMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosParamSetTosOrMask_Type.__name__ = "OctetString"
_DocsQosParamSetTosOrMask_Object = MibTableColumn
docsQosParamSetTosOrMask = _DocsQosParamSetTosOrMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 22),
    _DocsQosParamSetTosOrMask_Type()
)
docsQosParamSetTosOrMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetTosOrMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetTosOrMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.10")
if mibBuilder.loadTexts:
    docsQosParamSetTosOrMask.setDescription("Specifies the OR mask for IP TOS byte. See the description of docsQosParamSetTosAndMask for further details.")
_DocsQosParamSetMaxLatency_Type = Unsigned32
_DocsQosParamSetMaxLatency_Object = MibTableColumn
docsQosParamSetMaxLatency = _DocsQosParamSetMaxLatency_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 23),
    _DocsQosParamSetMaxLatency_Type()
)
docsQosParamSetMaxLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetMaxLatency.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetMaxLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosParamSetMaxLatency.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.7.1")
if mibBuilder.loadTexts:
    docsQosParamSetMaxLatency.setDescription("Specifies the maximum latency between the reception of a packet by the CMTS on its NSI and the forwarding of the packet to the RF interface. A value of 0 signifies no maximum latency enforced. This object only applies to downstream service flows. If the referenced parameter is not present in the corresponding downstream DOCSIS QOS Parameter Set, the default value is 0. This parameter is not applicable to upstream DOCSIS QOS Parameter Sets, and its value is reported as 0 in this case. ")


class _DocsQosParamSetType_Type(Integer32):
    """Custom type docsQosParamSetType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("admitted", 2),
          ("provisioned", 3))
    )


_DocsQosParamSetType_Type.__name__ = "Integer32"
_DocsQosParamSetType_Object = MibTableColumn
docsQosParamSetType = _DocsQosParamSetType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 24),
    _DocsQosParamSetType_Type()
)
docsQosParamSetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosParamSetType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetType.setReference("SP-RFIv1.1-I07-010829, 8.1.5")
if mibBuilder.loadTexts:
    docsQosParamSetType.setDescription("Defines the type of the QOS parameter set defined by this row. active(1) indicates the Active QOS parameter set, describing the service currently being provided by the Docsis MAC domain to the service flow. admitted(2) indicates the Admitted QOS Parameter Set, describing services reserved by by the Docsis MAC domain for use by the service flow. provisioned (3) describes the QOS Parameter Set defined in the DOCSIS CM Configuration file for the service flow.")


class _DocsQosParamSetRequestPolicyOct_Type(OctetString):
    """Custom type docsQosParamSetRequestPolicyOct based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_DocsQosParamSetRequestPolicyOct_Type.__name__ = "OctetString"
_DocsQosParamSetRequestPolicyOct_Object = MibTableColumn
docsQosParamSetRequestPolicyOct = _DocsQosParamSetRequestPolicyOct_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 25),
    _DocsQosParamSetRequestPolicyOct_Type()
)
docsQosParamSetRequestPolicyOct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetRequestPolicyOct.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetRequestPolicyOct.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.6.3")
if mibBuilder.loadTexts:
    docsQosParamSetRequestPolicyOct.setDescription("Specifies which transmit interval opportunities the CM omits for upstream transmission requests and packet transmissions. This object takes its default value for downstream service flows. Unless otherwise indicated, a bit value of 1 means that a CM must *not* use that opportunity for upstream transmission. Calling bit 0 the least significant bit of the least significant (4th) octet, and increasing bit number with significance, the bit definitions are as defined below: broadcastReqOpp(0): all CMs broadcast request opportunities priorityReqMulticastReq(1): priority request multicast request opportunities reqDataForReq(2): request/data opportunities for requests reqDataForData(3): request/data opportunities for data piggybackReqWithData(4): piggyback requests with data concatenateData(5): concatenate data fragmentData(6): fragment data suppresspayloadheaders(7): suppress payload headers dropPktsExceedUGSize(8): A value of 1 mean that service flow must drop packet that do not fit in the Unsolicited Grant size If the referenced parameter is not present in a QOS Parameter Set, the value of this object is reported as '00000000'H. ")


class _DocsQosParamSetBitMap_Type(Bits):
    """Custom type docsQosParamSetBitMap based on Bits"""
    namedValues = NamedValues(
        *(("trafficPriority", 0),
          ("maxTrafficRate", 1),
          ("maxTrafficBurst", 2),
          ("minReservedRate", 3),
          ("minReservedPkt", 4),
          ("activeTimeout", 5),
          ("admittedTimeout", 6),
          ("maxConcatBurst", 7),
          ("schedulingType", 8),
          ("requestPolicy", 9),
          ("nomPollInterval", 10),
          ("tolPollJitter", 11),
          ("unsolicitGrantSize", 12),
          ("nomGrantInterval", 13),
          ("tolGrantJitter", 14),
          ("grantsPerInterval", 15),
          ("tosOverwrite", 16),
          ("maxLatency", 17))
    )

_DocsQosParamSetBitMap_Type.__name__ = "Bits"
_DocsQosParamSetBitMap_Object = MibTableColumn
docsQosParamSetBitMap = _DocsQosParamSetBitMap_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 2, 1, 26),
    _DocsQosParamSetBitMap_Type()
)
docsQosParamSetBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosParamSetBitMap.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetBitMap.setDescription("This object indicates the set of QOS Parameter Set parameters actually signaled in the DOCSIS registration or dynamic service request message that created or modified the QOS Parameter Set. A bit is set to 1 when the parameter described by the indicated reference section is present in the original request. Note that when Service Class names are expanded, the registration or dynamic response message may contain parameters as expanded by the CMTS based on a stored service class. These expanded parameters are *not* indicated by a 1 bit in this object. Note that even though some QOS Parameter Set parameters may not be signalled in a message (so that the paramater's bit in this object is 0) the DOCSIS specification calls for default values to be used. These default values are reported as the corresponding object's value in the row. Note that BITS objects are encoded most significant bit first. For example, if bits 1 and 16 are set, the value of this object is the octet string '400080'H. ")
_DocsQosServiceFlowTable_Object = MibTable
docsQosServiceFlowTable = _DocsQosServiceFlowTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3)
)
if mibBuilder.loadTexts:
    docsQosServiceFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowTable.setDescription("This table describes the set of Docsis-QOS Service Flows in a managed device. ")
_DocsQosServiceFlowEntry_Object = MibTableRow
docsQosServiceFlowEntry = _DocsQosServiceFlowEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1)
)
docsQosServiceFlowEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsQosServiceFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowEntry.setDescription("Describes a service flow. An entry in the table exists for each Service Flow ID. The ifIndex is an ifType of docsCableMaclayer(127).")


class _DocsQosServiceFlowId_Type(Unsigned32):
    """Custom type docsQosServiceFlowId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsQosServiceFlowId_Type.__name__ = "Unsigned32"
_DocsQosServiceFlowId_Object = MibTableColumn
docsQosServiceFlowId = _DocsQosServiceFlowId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 1),
    _DocsQosServiceFlowId_Type()
)
docsQosServiceFlowId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosServiceFlowId.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowId.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.3.2")
if mibBuilder.loadTexts:
    docsQosServiceFlowId.setDescription("An index assigned to a service flow by CMTS.")


class _DocsQosServiceFlowProvisionedParamSetIndex_Type(Unsigned32):
    """Custom type docsQosServiceFlowProvisionedParamSetIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsQosServiceFlowProvisionedParamSetIndex_Type.__name__ = "Unsigned32"
_DocsQosServiceFlowProvisionedParamSetIndex_Object = MibTableColumn
docsQosServiceFlowProvisionedParamSetIndex = _DocsQosServiceFlowProvisionedParamSetIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 3),
    _DocsQosServiceFlowProvisionedParamSetIndex_Type()
)
docsQosServiceFlowProvisionedParamSetIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowProvisionedParamSetIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowProvisionedParamSetIndex.setDescription("This object is obsolete.")


class _DocsQosServiceFlowAdmittedParamSetIndex_Type(Unsigned32):
    """Custom type docsQosServiceFlowAdmittedParamSetIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsQosServiceFlowAdmittedParamSetIndex_Type.__name__ = "Unsigned32"
_DocsQosServiceFlowAdmittedParamSetIndex_Object = MibTableColumn
docsQosServiceFlowAdmittedParamSetIndex = _DocsQosServiceFlowAdmittedParamSetIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 4),
    _DocsQosServiceFlowAdmittedParamSetIndex_Type()
)
docsQosServiceFlowAdmittedParamSetIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowAdmittedParamSetIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowAdmittedParamSetIndex.setDescription("This object is obsolete.")


class _DocsQosServiceFlowActiveParamSetIndex_Type(Unsigned32):
    """Custom type docsQosServiceFlowActiveParamSetIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_DocsQosServiceFlowActiveParamSetIndex_Type.__name__ = "Unsigned32"
_DocsQosServiceFlowActiveParamSetIndex_Object = MibTableColumn
docsQosServiceFlowActiveParamSetIndex = _DocsQosServiceFlowActiveParamSetIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 5),
    _DocsQosServiceFlowActiveParamSetIndex_Type()
)
docsQosServiceFlowActiveParamSetIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowActiveParamSetIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowActiveParamSetIndex.setDescription("This object is obsolete.")


class _DocsQosServiceFlowSID_Type(Unsigned32):
    """Custom type docsQosServiceFlowSID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_DocsQosServiceFlowSID_Type.__name__ = "Unsigned32"
_DocsQosServiceFlowSID_Object = MibTableColumn
docsQosServiceFlowSID = _DocsQosServiceFlowSID_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 6),
    _DocsQosServiceFlowSID_Type()
)
docsQosServiceFlowSID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowSID.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowSID.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.3.3")
if mibBuilder.loadTexts:
    docsQosServiceFlowSID.setDescription("Service Identifier (SID) assigned to an admitted or active service flow. This object reports a value of 0 if a Service Id is not associated with the service flow. Only active or admitted upstream service flows will have a Service Id (SID).")
_DocsQosServiceFlowDirection_Type = IfDirection
_DocsQosServiceFlowDirection_Object = MibTableColumn
docsQosServiceFlowDirection = _DocsQosServiceFlowDirection_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 7),
    _DocsQosServiceFlowDirection_Type()
)
docsQosServiceFlowDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowDirection.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.1/2")
if mibBuilder.loadTexts:
    docsQosServiceFlowDirection.setDescription("The direction of the service flow.")
_DocsQosServiceFlowPrimary_Type = TruthValue
_DocsQosServiceFlowPrimary_Object = MibTableColumn
docsQosServiceFlowPrimary = _DocsQosServiceFlowPrimary_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 8),
    _DocsQosServiceFlowPrimary_Type()
)
docsQosServiceFlowPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowPrimary.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowPrimary.setReference("SP-RFIv1.1-I07-010829, Section 8.1 ")
if mibBuilder.loadTexts:
    docsQosServiceFlowPrimary.setDescription("Object reflects whether service flow is the primary or a secondary service flow. A primary service flow is the default service flow for otherwise unclassified traffic and all MAC messages.")


class _DocsQosServiceFlowActiveTimeout_Type(Integer32):
    """Custom type docsQosServiceFlowActiveTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceFlowActiveTimeout_Type.__name__ = "Integer32"
_DocsQosServiceFlowActiveTimeout_Object = MibTableColumn
docsQosServiceFlowActiveTimeout = _DocsQosServiceFlowActiveTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 9),
    _DocsQosServiceFlowActiveTimeout_Type()
)
docsQosServiceFlowActiveTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowActiveTimeout.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowActiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosServiceFlowActiveTimeout.setDescription("This object is obsolete.")


class _DocsQosServiceFlowAdmittedTimeout_Type(Integer32):
    """Custom type docsQosServiceFlowAdmittedTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceFlowAdmittedTimeout_Type.__name__ = "Integer32"
_DocsQosServiceFlowAdmittedTimeout_Object = MibTableColumn
docsQosServiceFlowAdmittedTimeout = _DocsQosServiceFlowAdmittedTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 10),
    _DocsQosServiceFlowAdmittedTimeout_Type()
)
docsQosServiceFlowAdmittedTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowAdmittedTimeout.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowAdmittedTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosServiceFlowAdmittedTimeout.setDescription("This object is obsolete.")
_DocsQosServiceFlowSchedulingType_Type = SchedulingType
_DocsQosServiceFlowSchedulingType_Object = MibTableColumn
docsQosServiceFlowSchedulingType = _DocsQosServiceFlowSchedulingType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 11),
    _DocsQosServiceFlowSchedulingType_Type()
)
docsQosServiceFlowSchedulingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowSchedulingType.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowSchedulingType.setDescription("This object is obsolete.")


class _DocsQosServiceFlowRequestPolicy_Type(OctetString):
    """Custom type docsQosServiceFlowRequestPolicy based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_DocsQosServiceFlowRequestPolicy_Type.__name__ = "OctetString"
_DocsQosServiceFlowRequestPolicy_Object = MibTableColumn
docsQosServiceFlowRequestPolicy = _DocsQosServiceFlowRequestPolicy_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 12),
    _DocsQosServiceFlowRequestPolicy_Type()
)
docsQosServiceFlowRequestPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowRequestPolicy.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowRequestPolicy.setDescription("This object is obsolete.")


class _DocsQosServiceFlowTosAndMask_Type(OctetString):
    """Custom type docsQosServiceFlowTosAndMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosServiceFlowTosAndMask_Type.__name__ = "OctetString"
_DocsQosServiceFlowTosAndMask_Object = MibTableColumn
docsQosServiceFlowTosAndMask = _DocsQosServiceFlowTosAndMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 13),
    _DocsQosServiceFlowTosAndMask_Type()
)
docsQosServiceFlowTosAndMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowTosAndMask.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowTosAndMask.setDescription("This object is obsolete.")


class _DocsQosServiceFlowTosOrMask_Type(OctetString):
    """Custom type docsQosServiceFlowTosOrMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosServiceFlowTosOrMask_Type.__name__ = "OctetString"
_DocsQosServiceFlowTosOrMask_Object = MibTableColumn
docsQosServiceFlowTosOrMask = _DocsQosServiceFlowTosOrMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 3, 1, 14),
    _DocsQosServiceFlowTosOrMask_Type()
)
docsQosServiceFlowTosOrMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowTosOrMask.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceFlowTosOrMask.setDescription("This object is obsolete.")
_DocsQosServiceFlowStatsTable_Object = MibTable
docsQosServiceFlowStatsTable = _DocsQosServiceFlowStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4)
)
if mibBuilder.loadTexts:
    docsQosServiceFlowStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowStatsTable.setDescription("This table describes statistics associated with the Service Flows in a managed device. ")
_DocsQosServiceFlowStatsEntry_Object = MibTableRow
docsQosServiceFlowStatsEntry = _DocsQosServiceFlowStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1)
)
docsQosServiceFlowStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsQosServiceFlowStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowStatsEntry.setDescription("Describes a set of service flow statistics. An entry in the table exists for each Service Flow ID. The ifIndex is an ifType of docsCableMaclayer(127).")
_DocsQosServiceFlowPkts_Type = Counter32
_DocsQosServiceFlowPkts_Object = MibTableColumn
docsQosServiceFlowPkts = _DocsQosServiceFlowPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 1),
    _DocsQosServiceFlowPkts_Type()
)
docsQosServiceFlowPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowPkts.setDescription("The number of Packet Data PDUs classified to this service flow. This object does not count MAC-specific management messages. CMs not classifying downstream packets may report this object's value as 0. ")
_DocsQosServiceFlowOctets_Type = Counter32
_DocsQosServiceFlowOctets_Object = MibTableColumn
docsQosServiceFlowOctets = _DocsQosServiceFlowOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 2),
    _DocsQosServiceFlowOctets_Type()
)
docsQosServiceFlowOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowOctets.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowOctets.setDescription("The number of octets transmitted on the Docsis RF network from the byte after the MAC header HCS to the end of the CRC for all packets counted in the docsQosServiceFlowPkts object for this row. Note that this counts the octets after payload header suppression has been applied. CMs not classifying to a downstream service flow may report this object's value as 0 for that flow. ")
_DocsQosServiceFlowTimeCreated_Type = TimeStamp
_DocsQosServiceFlowTimeCreated_Object = MibTableColumn
docsQosServiceFlowTimeCreated = _DocsQosServiceFlowTimeCreated_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 3),
    _DocsQosServiceFlowTimeCreated_Type()
)
docsQosServiceFlowTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowTimeCreated.setDescription("The value of sysUpTime when the service flow was created.")
_DocsQosServiceFlowTimeActive_Type = Counter32
_DocsQosServiceFlowTimeActive_Object = MibTableColumn
docsQosServiceFlowTimeActive = _DocsQosServiceFlowTimeActive_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 4),
    _DocsQosServiceFlowTimeActive_Type()
)
docsQosServiceFlowTimeActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowTimeActive.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowTimeActive.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosServiceFlowTimeActive.setDescription("The total time that service flow has been active.")
_DocsQosServiceFlowPHSUnknowns_Type = Counter32
_DocsQosServiceFlowPHSUnknowns_Object = MibTableColumn
docsQosServiceFlowPHSUnknowns = _DocsQosServiceFlowPHSUnknowns_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 5),
    _DocsQosServiceFlowPHSUnknowns_Type()
)
docsQosServiceFlowPHSUnknowns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowPHSUnknowns.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowPHSUnknowns.setDescription("The number of packets received on the service flow with an unknown payload header suppression index.")
_DocsQosServiceFlowPolicedDropPkts_Type = Counter32
_DocsQosServiceFlowPolicedDropPkts_Object = MibTableColumn
docsQosServiceFlowPolicedDropPkts = _DocsQosServiceFlowPolicedDropPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 6),
    _DocsQosServiceFlowPolicedDropPkts_Type()
)
docsQosServiceFlowPolicedDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowPolicedDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowPolicedDropPkts.setDescription("The number of packets dropped due to policing of the service flow, especially to limit the maximum rate of the flow.")
_DocsQosServiceFlowPolicedDelayPkts_Type = Counter32
_DocsQosServiceFlowPolicedDelayPkts_Object = MibTableColumn
docsQosServiceFlowPolicedDelayPkts = _DocsQosServiceFlowPolicedDelayPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 4, 1, 7),
    _DocsQosServiceFlowPolicedDelayPkts_Type()
)
docsQosServiceFlowPolicedDelayPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowPolicedDelayPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowPolicedDelayPkts.setDescription("The number of packet delayed due to policing of the service flow, especially to limit the maximum rate of the flow.")
_DocsQosUpstreamStatsTable_Object = MibTable
docsQosUpstreamStatsTable = _DocsQosUpstreamStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 5)
)
if mibBuilder.loadTexts:
    docsQosUpstreamStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosUpstreamStatsTable.setDescription("This table describes statistics associated with upstream service flows. All counted frames must be received without an FCS error.")
_DocsQosUpstreamStatsEntry_Object = MibTableRow
docsQosUpstreamStatsEntry = _DocsQosUpstreamStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 5, 1)
)
docsQosUpstreamStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosSID"),
)
if mibBuilder.loadTexts:
    docsQosUpstreamStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosUpstreamStatsEntry.setDescription("Describes a set of upstream service flow statistics. An entry in the table exists for each upstream Service Flow in a managed device. The ifIndex is an ifType of docsCableMaclayer(127).")


class _DocsQosSID_Type(Integer32):
    """Custom type docsQosSID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16383),
    )


_DocsQosSID_Type.__name__ = "Integer32"
_DocsQosSID_Object = MibTableColumn
docsQosSID = _DocsQosSID_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 5, 1, 1),
    _DocsQosSID_Type()
)
docsQosSID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosSID.setStatus("current")
if mibBuilder.loadTexts:
    docsQosSID.setDescription("Identifies a service id for an admitted or active upstream service flow.")
_DocsQosUpstreamFragments_Type = Counter32
_DocsQosUpstreamFragments_Object = MibTableColumn
docsQosUpstreamFragments = _DocsQosUpstreamFragments_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 5, 1, 2),
    _DocsQosUpstreamFragments_Type()
)
docsQosUpstreamFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosUpstreamFragments.setStatus("current")
if mibBuilder.loadTexts:
    docsQosUpstreamFragments.setDescription("The number of fragmentation headers received on an upstream service flow, regardless of whether the fragment was correctly reassembled into a valid packet. ")
_DocsQosUpstreamFragDiscards_Type = Counter32
_DocsQosUpstreamFragDiscards_Object = MibTableColumn
docsQosUpstreamFragDiscards = _DocsQosUpstreamFragDiscards_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 5, 1, 3),
    _DocsQosUpstreamFragDiscards_Type()
)
docsQosUpstreamFragDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosUpstreamFragDiscards.setStatus("current")
if mibBuilder.loadTexts:
    docsQosUpstreamFragDiscards.setDescription("The number of upstream fragments discarded and not assembled into a valid upstream packet.")
_DocsQosUpstreamConcatBursts_Type = Counter32
_DocsQosUpstreamConcatBursts_Object = MibTableColumn
docsQosUpstreamConcatBursts = _DocsQosUpstreamConcatBursts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 5, 1, 4),
    _DocsQosUpstreamConcatBursts_Type()
)
docsQosUpstreamConcatBursts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosUpstreamConcatBursts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosUpstreamConcatBursts.setDescription("The number of concatenation headers received on an upstream service flow.")
_DocsQosDynamicServiceStatsTable_Object = MibTable
docsQosDynamicServiceStatsTable = _DocsQosDynamicServiceStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6)
)
if mibBuilder.loadTexts:
    docsQosDynamicServiceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicServiceStatsTable.setDescription("This table describes statistics associated with the Dynamic Service Flows in a managed device. ")
_DocsQosDynamicServiceStatsEntry_Object = MibTableRow
docsQosDynamicServiceStatsEntry = _DocsQosDynamicServiceStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1)
)
docsQosDynamicServiceStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosIfDirection"),
)
if mibBuilder.loadTexts:
    docsQosDynamicServiceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicServiceStatsEntry.setDescription("Describes a set of dynamic service flow statistics. Two entries exist for each Docsis mac layer interface for the upstream and downstream direction. On the CMTS, the downstream direction row indicates messages transmitted or transactions originated by the CMTS. The upstream direction row indicates messages received or transaction originated by the CM. On the CM, the downstream direction row indicates messages received or transactions originated by the CMTS. The upstream direction row indicates messages transmitted by the CM or transactions originated by the CM. The ifIndex is an ifType of docsCableMaclayer(127).")
_DocsQosIfDirection_Type = IfDirection
_DocsQosIfDirection_Object = MibTableColumn
docsQosIfDirection = _DocsQosIfDirection_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 1),
    _DocsQosIfDirection_Type()
)
docsQosIfDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosIfDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsQosIfDirection.setDescription("The direction of interface.")
_DocsQosDSAReqs_Type = Counter32
_DocsQosDSAReqs_Object = MibTableColumn
docsQosDSAReqs = _DocsQosDSAReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 2),
    _DocsQosDSAReqs_Type()
)
docsQosDSAReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSAReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSAReqs.setDescription("The number of Dynamic Service Addition Requests, including retries.")
_DocsQosDSARsps_Type = Counter32
_DocsQosDSARsps_Object = MibTableColumn
docsQosDSARsps = _DocsQosDSARsps_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 3),
    _DocsQosDSARsps_Type()
)
docsQosDSARsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSARsps.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSARsps.setDescription("The number of Dynamic Service Addition Responses, including retries.")
_DocsQosDSAAcks_Type = Counter32
_DocsQosDSAAcks_Object = MibTableColumn
docsQosDSAAcks = _DocsQosDSAAcks_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 4),
    _DocsQosDSAAcks_Type()
)
docsQosDSAAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSAAcks.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSAAcks.setDescription("The number of Dynamic Service Addition Acknowledgements, including retries.")
_DocsQosDSCReqs_Type = Counter32
_DocsQosDSCReqs_Object = MibTableColumn
docsQosDSCReqs = _DocsQosDSCReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 5),
    _DocsQosDSCReqs_Type()
)
docsQosDSCReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSCReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSCReqs.setDescription("The number of Dynamic Service Change Requests, including retries.")
_DocsQosDSCRsps_Type = Counter32
_DocsQosDSCRsps_Object = MibTableColumn
docsQosDSCRsps = _DocsQosDSCRsps_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 6),
    _DocsQosDSCRsps_Type()
)
docsQosDSCRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSCRsps.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSCRsps.setDescription("The number of Dynamic Service Change Responses, including retries.")
_DocsQosDSCAcks_Type = Counter32
_DocsQosDSCAcks_Object = MibTableColumn
docsQosDSCAcks = _DocsQosDSCAcks_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 7),
    _DocsQosDSCAcks_Type()
)
docsQosDSCAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSCAcks.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSCAcks.setDescription("The number of Dynamic Service Change Acknowledgements, including retries.")
_DocsQosDSDReqs_Type = Counter32
_DocsQosDSDReqs_Object = MibTableColumn
docsQosDSDReqs = _DocsQosDSDReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 8),
    _DocsQosDSDReqs_Type()
)
docsQosDSDReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSDReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSDReqs.setDescription("The number of Dynamic Service Delete Requests, including retries.")
_DocsQosDSDRsps_Type = Counter32
_DocsQosDSDRsps_Object = MibTableColumn
docsQosDSDRsps = _DocsQosDSDRsps_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 9),
    _DocsQosDSDRsps_Type()
)
docsQosDSDRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDSDRsps.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDSDRsps.setDescription("The number of Dynamic Service Delete Responses, including retries.")
_DocsQosDynamicAdds_Type = Counter32
_DocsQosDynamicAdds_Object = MibTableColumn
docsQosDynamicAdds = _DocsQosDynamicAdds_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 10),
    _DocsQosDynamicAdds_Type()
)
docsQosDynamicAdds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDynamicAdds.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicAdds.setDescription("The number of successful Dynamic Service Addition transactions.")
_DocsQosDynamicAddFails_Type = Counter32
_DocsQosDynamicAddFails_Object = MibTableColumn
docsQosDynamicAddFails = _DocsQosDynamicAddFails_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 11),
    _DocsQosDynamicAddFails_Type()
)
docsQosDynamicAddFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDynamicAddFails.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicAddFails.setDescription("The number of failed Dynamic Service Addition transactions.")
_DocsQosDynamicChanges_Type = Counter32
_DocsQosDynamicChanges_Object = MibTableColumn
docsQosDynamicChanges = _DocsQosDynamicChanges_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 12),
    _DocsQosDynamicChanges_Type()
)
docsQosDynamicChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDynamicChanges.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicChanges.setDescription("The number of successful Dynamic Service Change transactions.")
_DocsQosDynamicChangeFails_Type = Counter32
_DocsQosDynamicChangeFails_Object = MibTableColumn
docsQosDynamicChangeFails = _DocsQosDynamicChangeFails_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 13),
    _DocsQosDynamicChangeFails_Type()
)
docsQosDynamicChangeFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDynamicChangeFails.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicChangeFails.setDescription("The number of failed Dynamic Service Change transactions.")
_DocsQosDynamicDeletes_Type = Counter32
_DocsQosDynamicDeletes_Object = MibTableColumn
docsQosDynamicDeletes = _DocsQosDynamicDeletes_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 14),
    _DocsQosDynamicDeletes_Type()
)
docsQosDynamicDeletes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDynamicDeletes.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicDeletes.setDescription("The number of successful Dynamic Service Delete transactions.")
_DocsQosDynamicDeleteFails_Type = Counter32
_DocsQosDynamicDeleteFails_Object = MibTableColumn
docsQosDynamicDeleteFails = _DocsQosDynamicDeleteFails_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 15),
    _DocsQosDynamicDeleteFails_Type()
)
docsQosDynamicDeleteFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDynamicDeleteFails.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDynamicDeleteFails.setDescription("The number of failed Dynamic Service Delete transactions.")
_DocsQosDCCReqs_Type = Counter32
_DocsQosDCCReqs_Object = MibTableColumn
docsQosDCCReqs = _DocsQosDCCReqs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 16),
    _DocsQosDCCReqs_Type()
)
docsQosDCCReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCReqs.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCReqs.setDescription("The number of Dynamic Channel Change Request messages traversing an interface. This count is nonzero only on downstream direction rows. This count should include number of retries.")
_DocsQosDCCRsps_Type = Counter32
_DocsQosDCCRsps_Object = MibTableColumn
docsQosDCCRsps = _DocsQosDCCRsps_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 17),
    _DocsQosDCCRsps_Type()
)
docsQosDCCRsps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCRsps.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCRsps.setDescription("The number of Dynamic Channel Change Response messages traversing an interface. This count is nonzero only on upstream direction rows. This count should include number of retries.")
_DocsQosDCCAcks_Type = Counter32
_DocsQosDCCAcks_Object = MibTableColumn
docsQosDCCAcks = _DocsQosDCCAcks_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 18),
    _DocsQosDCCAcks_Type()
)
docsQosDCCAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCAcks.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCAcks.setDescription("The number of Dynamic Channel Change Acknowledgement messages traversing an interface. This count is nonzero only on downstream direction rows. This count should include number of retries.")
_DocsQosDCCs_Type = Counter32
_DocsQosDCCs_Object = MibTableColumn
docsQosDCCs = _DocsQosDCCs_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 19),
    _DocsQosDCCs_Type()
)
docsQosDCCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCs.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCs.setDescription("The number of successful Dynamic Channel Change transactions. This count is nonzero only on downstream direction rows.")
_DocsQosDCCFails_Type = Counter32
_DocsQosDCCFails_Object = MibTableColumn
docsQosDCCFails = _DocsQosDCCFails_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 20),
    _DocsQosDCCFails_Type()
)
docsQosDCCFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCFails.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCFails.setDescription("The number of failed Dynamic Channel Change transactions. This count is nonzero only on downstream direction rows.")
_DocsQosDCCRspDeparts_Type = Counter32
_DocsQosDCCRspDeparts_Object = MibTableColumn
docsQosDCCRspDeparts = _DocsQosDCCRspDeparts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 21),
    _DocsQosDCCRspDeparts_Type()
)
docsQosDCCRspDeparts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCRspDeparts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCRspDeparts.setReference("SP-RFIv2.0-I04-037030, Figures 11-59, 11-60, 11-61, 11-62")
if mibBuilder.loadTexts:
    docsQosDCCRspDeparts.setDescription("The number of Dynamic Channel Change Response (depart) messages traversing an interface. This count is only counted on upstream direction rows.")
_DocsQosDCCRspArrives_Type = Counter32
_DocsQosDCCRspArrives_Object = MibTableColumn
docsQosDCCRspArrives = _DocsQosDCCRspArrives_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 6, 1, 22),
    _DocsQosDCCRspArrives_Type()
)
docsQosDCCRspArrives.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosDCCRspArrives.setStatus("current")
if mibBuilder.loadTexts:
    docsQosDCCRspArrives.setReference("SP-RFIv2.0-I04-037030, Figures 11-59, 11-60, 11-61, 11-62")
if mibBuilder.loadTexts:
    docsQosDCCRspArrives.setDescription("The number of Dynamic Channel Change Response (arrive) messages traversing an interface. This count is only counted on upstream direction rows. This count should include number of retries.")
_DocsQosServiceFlowLogTable_Object = MibTable
docsQosServiceFlowLogTable = _DocsQosServiceFlowLogTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7)
)
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTable.setDescription("This table contains a log of the disconnected Service Flows in a managed device.")
_DocsQosServiceFlowLogEntry_Object = MibTableRow
docsQosServiceFlowLogEntry = _DocsQosServiceFlowLogEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1)
)
docsQosServiceFlowLogEntry.setIndexNames(
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowLogIndex"),
)
if mibBuilder.loadTexts:
    docsQosServiceFlowLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogEntry.setDescription("The information regarding a single disconnected service flow.")
_DocsQosServiceFlowLogIndex_Type = Unsigned32
_DocsQosServiceFlowLogIndex_Object = MibTableColumn
docsQosServiceFlowLogIndex = _DocsQosServiceFlowLogIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 1),
    _DocsQosServiceFlowLogIndex_Type()
)
docsQosServiceFlowLogIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogIndex.setDescription("Unique index for a logged service flow.")
_DocsQosServiceFlowLogIfIndex_Type = InterfaceIndex
_DocsQosServiceFlowLogIfIndex_Object = MibTableColumn
docsQosServiceFlowLogIfIndex = _DocsQosServiceFlowLogIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 2),
    _DocsQosServiceFlowLogIfIndex_Type()
)
docsQosServiceFlowLogIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogIfIndex.setDescription("The ifIndex of ifType docsCableMaclayer(127) on the CMTS where the service flow was present.")


class _DocsQosServiceFlowLogSFID_Type(Unsigned32):
    """Custom type docsQosServiceFlowLogSFID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsQosServiceFlowLogSFID_Type.__name__ = "Unsigned32"
_DocsQosServiceFlowLogSFID_Object = MibTableColumn
docsQosServiceFlowLogSFID = _DocsQosServiceFlowLogSFID_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 3),
    _DocsQosServiceFlowLogSFID_Type()
)
docsQosServiceFlowLogSFID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogSFID.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogSFID.setDescription("The index assigned to the service flow by the CMTS.")
_DocsQosServiceFlowLogCmMac_Type = MacAddress
_DocsQosServiceFlowLogCmMac_Object = MibTableColumn
docsQosServiceFlowLogCmMac = _DocsQosServiceFlowLogCmMac_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 4),
    _DocsQosServiceFlowLogCmMac_Type()
)
docsQosServiceFlowLogCmMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogCmMac.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogCmMac.setDescription("The MAC address for the cable modem associated with the service flow.")
_DocsQosServiceFlowLogPkts_Type = Counter32
_DocsQosServiceFlowLogPkts_Object = MibTableColumn
docsQosServiceFlowLogPkts = _DocsQosServiceFlowLogPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 5),
    _DocsQosServiceFlowLogPkts_Type()
)
docsQosServiceFlowLogPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPkts.setDescription("The number of packets counted on this service flow after payload header suppression.")
_DocsQosServiceFlowLogOctets_Type = Counter32
_DocsQosServiceFlowLogOctets_Object = MibTableColumn
docsQosServiceFlowLogOctets = _DocsQosServiceFlowLogOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 6),
    _DocsQosServiceFlowLogOctets_Type()
)
docsQosServiceFlowLogOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogOctets.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogOctets.setDescription("The number of octets counted on this service flow after payload header suppression.")
_DocsQosServiceFlowLogTimeDeleted_Type = TimeStamp
_DocsQosServiceFlowLogTimeDeleted_Object = MibTableColumn
docsQosServiceFlowLogTimeDeleted = _DocsQosServiceFlowLogTimeDeleted_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 7),
    _DocsQosServiceFlowLogTimeDeleted_Type()
)
docsQosServiceFlowLogTimeDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeDeleted.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeDeleted.setDescription("The value of sysUpTime when the service flow was deleted.")
_DocsQosServiceFlowLogTimeCreated_Type = TimeStamp
_DocsQosServiceFlowLogTimeCreated_Object = MibTableColumn
docsQosServiceFlowLogTimeCreated = _DocsQosServiceFlowLogTimeCreated_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 8),
    _DocsQosServiceFlowLogTimeCreated_Type()
)
docsQosServiceFlowLogTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeCreated.setDescription("The value of sysUpTime when the service flow was created.")
_DocsQosServiceFlowLogTimeActive_Type = Counter32
_DocsQosServiceFlowLogTimeActive_Object = MibTableColumn
docsQosServiceFlowLogTimeActive = _DocsQosServiceFlowLogTimeActive_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 9),
    _DocsQosServiceFlowLogTimeActive_Type()
)
docsQosServiceFlowLogTimeActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeActive.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeActive.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogTimeActive.setDescription("The total time that service flow was active.")
_DocsQosServiceFlowLogDirection_Type = IfDirection
_DocsQosServiceFlowLogDirection_Object = MibTableColumn
docsQosServiceFlowLogDirection = _DocsQosServiceFlowLogDirection_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 11),
    _DocsQosServiceFlowLogDirection_Type()
)
docsQosServiceFlowLogDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogDirection.setDescription("The value of docsQosServiceFlowDirection for the service flow.")
_DocsQosServiceFlowLogPrimary_Type = TruthValue
_DocsQosServiceFlowLogPrimary_Object = MibTableColumn
docsQosServiceFlowLogPrimary = _DocsQosServiceFlowLogPrimary_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 12),
    _DocsQosServiceFlowLogPrimary_Type()
)
docsQosServiceFlowLogPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPrimary.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPrimary.setDescription("The value of docsQosServiceFlowPrimary for the service flow.")
_DocsQosServiceFlowLogServiceClassName_Type = DisplayString
_DocsQosServiceFlowLogServiceClassName_Object = MibTableColumn
docsQosServiceFlowLogServiceClassName = _DocsQosServiceFlowLogServiceClassName_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 13),
    _DocsQosServiceFlowLogServiceClassName_Type()
)
docsQosServiceFlowLogServiceClassName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogServiceClassName.setDescription("The value of docsQosParamSetServiceClassName for the provisioned QOS Parameter Set of the service flow.")
_DocsQosServiceFlowLogPolicedDropPkts_Type = Counter32
_DocsQosServiceFlowLogPolicedDropPkts_Object = MibTableColumn
docsQosServiceFlowLogPolicedDropPkts = _DocsQosServiceFlowLogPolicedDropPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 14),
    _DocsQosServiceFlowLogPolicedDropPkts_Type()
)
docsQosServiceFlowLogPolicedDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPolicedDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPolicedDropPkts.setDescription("The final value of docsQosServiceFlowPolicedDropPkts for the service flow.")
_DocsQosServiceFlowLogPolicedDelayPkts_Type = Counter32
_DocsQosServiceFlowLogPolicedDelayPkts_Object = MibTableColumn
docsQosServiceFlowLogPolicedDelayPkts = _DocsQosServiceFlowLogPolicedDelayPkts_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 15),
    _DocsQosServiceFlowLogPolicedDelayPkts_Type()
)
docsQosServiceFlowLogPolicedDelayPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPolicedDelayPkts.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogPolicedDelayPkts.setDescription("The final value of docsQosServiceFlowPolicedDelayPkts for the service flow.")


class _DocsQosServiceFlowLogControl_Type(Integer32):
    """Custom type docsQosServiceFlowLogControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("destroy", 6))
    )


_DocsQosServiceFlowLogControl_Type.__name__ = "Integer32"
_DocsQosServiceFlowLogControl_Object = MibTableColumn
docsQosServiceFlowLogControl = _DocsQosServiceFlowLogControl_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 7, 1, 16),
    _DocsQosServiceFlowLogControl_Type()
)
docsQosServiceFlowLogControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogControl.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceFlowLogControl.setDescription("Setting this object to the value destroy(6) removes this entry from the table. Reading this object return the value active(1).")
_DocsQosServiceClassTable_Object = MibTable
docsQosServiceClassTable = _DocsQosServiceClassTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8)
)
if mibBuilder.loadTexts:
    docsQosServiceClassTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassTable.setDescription("This table describes the set of Docsis-QOS Service Classes in a CMTS. ")
_DocsQosServiceClassEntry_Object = MibTableRow
docsQosServiceClassEntry = _DocsQosServiceClassEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1)
)
docsQosServiceClassEntry.setIndexNames(
    (0, "DOCS-QOS-MIB", "docsQosServiceClassName"),
)
if mibBuilder.loadTexts:
    docsQosServiceClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassEntry.setDescription("A provisioned service class on a CMTS. Each entry defines a template for certain DOCSIS QOS Parameter Set values. When a CM creates or modifies an Admitted QOS Parameter Set for a Service Flow, it may reference a Service Class Name instead of providing explicit QOS Parameter Set values. In this case, the CMTS populates the QOS Parameter Set with the applicable corresponding values from the named Service Class. Subsequent changes to a Service Class row do *not* affect the QOS Parameter Set values of any service flows already admitted. A service class template applies to only a single direction, as indicated in the docsQosServiceClassDirection object. ")


class _DocsQosServiceClassName_Type(DisplayString):
    """Custom type docsQosServiceClassName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_DocsQosServiceClassName_Type.__name__ = "DisplayString"
_DocsQosServiceClassName_Object = MibTableColumn
docsQosServiceClassName = _DocsQosServiceClassName_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 1),
    _DocsQosServiceClassName_Type()
)
docsQosServiceClassName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosServiceClassName.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassName.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    docsQosServiceClassName.setDescription("Service Class Name. DOCSIS specifies that the maximum size is 15 printable ASCII characters with a terminating zero. The terminating zero is not represented in this DisplayString syntax object. ")


class _DocsQosServiceClassParamSetIndex_Type(Unsigned32):
    """Custom type docsQosServiceClassParamSetIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsQosServiceClassParamSetIndex_Type.__name__ = "Unsigned32"
_DocsQosServiceClassParamSetIndex_Object = MibTableColumn
docsQosServiceClassParamSetIndex = _DocsQosServiceClassParamSetIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 2),
    _DocsQosServiceClassParamSetIndex_Type()
)
docsQosServiceClassParamSetIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassParamSetIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosServiceClassParamSetIndex.setDescription("This object is obsolete.")
_DocsQosServiceClassStatus_Type = RowStatus
_DocsQosServiceClassStatus_Object = MibTableColumn
docsQosServiceClassStatus = _DocsQosServiceClassStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 3),
    _DocsQosServiceClassStatus_Type()
)
docsQosServiceClassStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassStatus.setDescription("Used to create or delete rows in this table.")


class _DocsQosServiceClassPriority_Type(Integer32):
    """Custom type docsQosServiceClassPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_DocsQosServiceClassPriority_Type.__name__ = "Integer32"
_DocsQosServiceClassPriority_Object = MibTableColumn
docsQosServiceClassPriority = _DocsQosServiceClassPriority_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 4),
    _DocsQosServiceClassPriority_Type()
)
docsQosServiceClassPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassPriority.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPriority.setDescription("Template for docsQosParamSetPriority.")


class _DocsQosServiceClassMaxTrafficRate_Type(BitRate):
    """Custom type docsQosServiceClassMaxTrafficRate based on BitRate"""
    defaultValue = 0


_DocsQosServiceClassMaxTrafficRate_Type.__name__ = "BitRate"
_DocsQosServiceClassMaxTrafficRate_Object = MibTableColumn
docsQosServiceClassMaxTrafficRate = _DocsQosServiceClassMaxTrafficRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 5),
    _DocsQosServiceClassMaxTrafficRate_Type()
)
docsQosServiceClassMaxTrafficRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxTrafficRate.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxTrafficRate.setDescription("Template for docsQosParamSetMaxTrafficRate.")


class _DocsQosServiceClassMaxTrafficBurst_Type(Unsigned32):
    """Custom type docsQosServiceClassMaxTrafficBurst based on Unsigned32"""
    defaultValue = 1522


_DocsQosServiceClassMaxTrafficBurst_Type.__name__ = "Unsigned32"
_DocsQosServiceClassMaxTrafficBurst_Object = MibTableColumn
docsQosServiceClassMaxTrafficBurst = _DocsQosServiceClassMaxTrafficBurst_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 6),
    _DocsQosServiceClassMaxTrafficBurst_Type()
)
docsQosServiceClassMaxTrafficBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxTrafficBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxTrafficBurst.setDescription("Template for docsQosParamSetMaxTrafficBurst.")


class _DocsQosServiceClassMinReservedRate_Type(BitRate):
    """Custom type docsQosServiceClassMinReservedRate based on BitRate"""
    defaultValue = 0


_DocsQosServiceClassMinReservedRate_Type.__name__ = "BitRate"
_DocsQosServiceClassMinReservedRate_Object = MibTableColumn
docsQosServiceClassMinReservedRate = _DocsQosServiceClassMinReservedRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 7),
    _DocsQosServiceClassMinReservedRate_Type()
)
docsQosServiceClassMinReservedRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassMinReservedRate.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassMinReservedRate.setDescription("Template for docsQosParamSEtMinReservedRate.")


class _DocsQosServiceClassMinReservedPkt_Type(Integer32):
    """Custom type docsQosServiceClassMinReservedPkt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceClassMinReservedPkt_Type.__name__ = "Integer32"
_DocsQosServiceClassMinReservedPkt_Object = MibTableColumn
docsQosServiceClassMinReservedPkt = _DocsQosServiceClassMinReservedPkt_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 8),
    _DocsQosServiceClassMinReservedPkt_Type()
)
docsQosServiceClassMinReservedPkt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassMinReservedPkt.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassMinReservedPkt.setDescription("Template for docsQosParamSetMinReservedPkt.")


class _DocsQosServiceClassMaxConcatBurst_Type(Integer32):
    """Custom type docsQosServiceClassMaxConcatBurst based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceClassMaxConcatBurst_Type.__name__ = "Integer32"
_DocsQosServiceClassMaxConcatBurst_Object = MibTableColumn
docsQosServiceClassMaxConcatBurst = _DocsQosServiceClassMaxConcatBurst_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 9),
    _DocsQosServiceClassMaxConcatBurst_Type()
)
docsQosServiceClassMaxConcatBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxConcatBurst.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxConcatBurst.setDescription("Template for docsQosParamSetMaxConcatBurst.")


class _DocsQosServiceClassNomPollInterval_Type(Unsigned32):
    """Custom type docsQosServiceClassNomPollInterval based on Unsigned32"""
    defaultValue = 0


_DocsQosServiceClassNomPollInterval_Type.__name__ = "Unsigned32"
_DocsQosServiceClassNomPollInterval_Object = MibTableColumn
docsQosServiceClassNomPollInterval = _DocsQosServiceClassNomPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 10),
    _DocsQosServiceClassNomPollInterval_Type()
)
docsQosServiceClassNomPollInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassNomPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassNomPollInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosServiceClassNomPollInterval.setDescription("Template for docsQosParamSetNomPollInterval.")


class _DocsQosServiceClassTolPollJitter_Type(Unsigned32):
    """Custom type docsQosServiceClassTolPollJitter based on Unsigned32"""
    defaultValue = 0


_DocsQosServiceClassTolPollJitter_Type.__name__ = "Unsigned32"
_DocsQosServiceClassTolPollJitter_Object = MibTableColumn
docsQosServiceClassTolPollJitter = _DocsQosServiceClassTolPollJitter_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 11),
    _DocsQosServiceClassTolPollJitter_Type()
)
docsQosServiceClassTolPollJitter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassTolPollJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassTolPollJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosServiceClassTolPollJitter.setDescription("Template for docsQosParamSetTolPollJitter.")


class _DocsQosServiceClassUnsolicitGrantSize_Type(Integer32):
    """Custom type docsQosServiceClassUnsolicitGrantSize based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceClassUnsolicitGrantSize_Type.__name__ = "Integer32"
_DocsQosServiceClassUnsolicitGrantSize_Object = MibTableColumn
docsQosServiceClassUnsolicitGrantSize = _DocsQosServiceClassUnsolicitGrantSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 12),
    _DocsQosServiceClassUnsolicitGrantSize_Type()
)
docsQosServiceClassUnsolicitGrantSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassUnsolicitGrantSize.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassUnsolicitGrantSize.setDescription("Template for docsQosParamSetUnsolicitGrantSize.")


class _DocsQosServiceClassNomGrantInterval_Type(Unsigned32):
    """Custom type docsQosServiceClassNomGrantInterval based on Unsigned32"""
    defaultValue = 0


_DocsQosServiceClassNomGrantInterval_Type.__name__ = "Unsigned32"
_DocsQosServiceClassNomGrantInterval_Object = MibTableColumn
docsQosServiceClassNomGrantInterval = _DocsQosServiceClassNomGrantInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 13),
    _DocsQosServiceClassNomGrantInterval_Type()
)
docsQosServiceClassNomGrantInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassNomGrantInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassNomGrantInterval.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosServiceClassNomGrantInterval.setDescription("Template for docsQosParamSetNomGrantInterval.")


class _DocsQosServiceClassTolGrantJitter_Type(Unsigned32):
    """Custom type docsQosServiceClassTolGrantJitter based on Unsigned32"""
    defaultValue = 0


_DocsQosServiceClassTolGrantJitter_Type.__name__ = "Unsigned32"
_DocsQosServiceClassTolGrantJitter_Object = MibTableColumn
docsQosServiceClassTolGrantJitter = _DocsQosServiceClassTolGrantJitter_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 14),
    _DocsQosServiceClassTolGrantJitter_Type()
)
docsQosServiceClassTolGrantJitter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassTolGrantJitter.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassTolGrantJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosServiceClassTolGrantJitter.setDescription("Template for docsQosParamSetTolGrantJitter.")


class _DocsQosServiceClassGrantsPerInterval_Type(Integer32):
    """Custom type docsQosServiceClassGrantsPerInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_DocsQosServiceClassGrantsPerInterval_Type.__name__ = "Integer32"
_DocsQosServiceClassGrantsPerInterval_Object = MibTableColumn
docsQosServiceClassGrantsPerInterval = _DocsQosServiceClassGrantsPerInterval_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 15),
    _DocsQosServiceClassGrantsPerInterval_Type()
)
docsQosServiceClassGrantsPerInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassGrantsPerInterval.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassGrantsPerInterval.setDescription("Template for docsQosParamSetGrantsPerInterval.")


class _DocsQosServiceClassMaxLatency_Type(Unsigned32):
    """Custom type docsQosServiceClassMaxLatency based on Unsigned32"""
    defaultValue = 0


_DocsQosServiceClassMaxLatency_Type.__name__ = "Unsigned32"
_DocsQosServiceClassMaxLatency_Object = MibTableColumn
docsQosServiceClassMaxLatency = _DocsQosServiceClassMaxLatency_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 16),
    _DocsQosServiceClassMaxLatency_Type()
)
docsQosServiceClassMaxLatency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxLatency.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxLatency.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.7.1")
if mibBuilder.loadTexts:
    docsQosServiceClassMaxLatency.setDescription("Template for docsQosParamSetClassMaxLatency.")


class _DocsQosServiceClassActiveTimeout_Type(Integer32):
    """Custom type docsQosServiceClassActiveTimeout based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceClassActiveTimeout_Type.__name__ = "Integer32"
_DocsQosServiceClassActiveTimeout_Object = MibTableColumn
docsQosServiceClassActiveTimeout = _DocsQosServiceClassActiveTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 17),
    _DocsQosServiceClassActiveTimeout_Type()
)
docsQosServiceClassActiveTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassActiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassActiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosServiceClassActiveTimeout.setDescription("Template for docsQosParamSetActiveTimeout.")


class _DocsQosServiceClassAdmittedTimeout_Type(Integer32):
    """Custom type docsQosServiceClassAdmittedTimeout based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_DocsQosServiceClassAdmittedTimeout_Type.__name__ = "Integer32"
_DocsQosServiceClassAdmittedTimeout_Object = MibTableColumn
docsQosServiceClassAdmittedTimeout = _DocsQosServiceClassAdmittedTimeout_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 18),
    _DocsQosServiceClassAdmittedTimeout_Type()
)
docsQosServiceClassAdmittedTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassAdmittedTimeout.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassAdmittedTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    docsQosServiceClassAdmittedTimeout.setDescription("Template for docsQosParamSetAdmittedTimeout.")


class _DocsQosServiceClassSchedulingType_Type(SchedulingType):
    """Custom type docsQosServiceClassSchedulingType based on SchedulingType"""
    defaultValue = 2


_DocsQosServiceClassSchedulingType_Type.__name__ = "SchedulingType"
_DocsQosServiceClassSchedulingType_Object = MibTableColumn
docsQosServiceClassSchedulingType = _DocsQosServiceClassSchedulingType_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 19),
    _DocsQosServiceClassSchedulingType_Type()
)
docsQosServiceClassSchedulingType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassSchedulingType.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassSchedulingType.setDescription("Template for docsQosParamSetSchedulingType.")


class _DocsQosServiceClassRequestPolicy_Type(OctetString):
    """Custom type docsQosServiceClassRequestPolicy based on OctetString"""
    defaultHexValue = "00000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_DocsQosServiceClassRequestPolicy_Type.__name__ = "OctetString"
_DocsQosServiceClassRequestPolicy_Object = MibTableColumn
docsQosServiceClassRequestPolicy = _DocsQosServiceClassRequestPolicy_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 20),
    _DocsQosServiceClassRequestPolicy_Type()
)
docsQosServiceClassRequestPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassRequestPolicy.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassRequestPolicy.setDescription("Template for docsQosParamSetRequestPolicyOct.")


class _DocsQosServiceClassTosAndMask_Type(OctetString):
    """Custom type docsQosServiceClassTosAndMask based on OctetString"""
    defaultHexValue = "FF"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosServiceClassTosAndMask_Type.__name__ = "OctetString"
_DocsQosServiceClassTosAndMask_Object = MibTableColumn
docsQosServiceClassTosAndMask = _DocsQosServiceClassTosAndMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 21),
    _DocsQosServiceClassTosAndMask_Type()
)
docsQosServiceClassTosAndMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassTosAndMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassTosAndMask.setDescription("Template for docsQosParamSetTosAndMask.")


class _DocsQosServiceClassTosOrMask_Type(OctetString):
    """Custom type docsQosServiceClassTosOrMask based on OctetString"""
    defaultHexValue = "00"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_DocsQosServiceClassTosOrMask_Type.__name__ = "OctetString"
_DocsQosServiceClassTosOrMask_Object = MibTableColumn
docsQosServiceClassTosOrMask = _DocsQosServiceClassTosOrMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 22),
    _DocsQosServiceClassTosOrMask_Type()
)
docsQosServiceClassTosOrMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassTosOrMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassTosOrMask.setDescription("Template for docsQosParamSetTosOrMask.")


class _DocsQosServiceClassDirection_Type(IfDirection):
    """Custom type docsQosServiceClassDirection based on IfDirection"""
    defaultValue = 2


_DocsQosServiceClassDirection_Type.__name__ = "IfDirection"
_DocsQosServiceClassDirection_Object = MibTableColumn
docsQosServiceClassDirection = _DocsQosServiceClassDirection_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 8, 1, 23),
    _DocsQosServiceClassDirection_Type()
)
docsQosServiceClassDirection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassDirection.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassDirection.setDescription("Specifies whether the service class template applies to upstream or downstream service flows.")
_DocsQosServiceClassPolicyTable_Object = MibTable
docsQosServiceClassPolicyTable = _DocsQosServiceClassPolicyTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 9)
)
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyTable.setReference("SP-RFIv1.1-I07-010829, Appendix E.2.1")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyTable.setDescription("This table describes the set of Docsis-QOS Service Class Policies. This table is an adjunct to the docsDevFilterPolicy table. Entries in docsDevFilterPolicy table can point to specific rows in this table. This table permits mapping a packet to a service class name of an active service flow so long as a classifier does not exist at a higher priority. ")
_DocsQosServiceClassPolicyEntry_Object = MibTableRow
docsQosServiceClassPolicyEntry = _DocsQosServiceClassPolicyEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 9, 1)
)
docsQosServiceClassPolicyEntry.setIndexNames(
    (0, "DOCS-QOS-MIB", "docsQosServiceClassPolicyIndex"),
)
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyEntry.setDescription("A service class name policy entry.")


class _DocsQosServiceClassPolicyIndex_Type(Integer32):
    """Custom type docsQosServiceClassPolicyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_DocsQosServiceClassPolicyIndex_Type.__name__ = "Integer32"
_DocsQosServiceClassPolicyIndex_Object = MibTableColumn
docsQosServiceClassPolicyIndex = _DocsQosServiceClassPolicyIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 9, 1, 1),
    _DocsQosServiceClassPolicyIndex_Type()
)
docsQosServiceClassPolicyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyIndex.setDescription("Index value to uniquely identify an entry in this table.")
_DocsQosServiceClassPolicyName_Type = DisplayString
_DocsQosServiceClassPolicyName_Object = MibTableColumn
docsQosServiceClassPolicyName = _DocsQosServiceClassPolicyName_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 9, 1, 2),
    _DocsQosServiceClassPolicyName_Type()
)
docsQosServiceClassPolicyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyName.setReference("SP-RFIv1.1-I07-010829, Appendix E.2.1")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyName.setDescription("Service Class Name to identify the name of the service class flow to which the packet should be directed.")


class _DocsQosServiceClassPolicyRulePriority_Type(Integer32):
    """Custom type docsQosServiceClassPolicyRulePriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsQosServiceClassPolicyRulePriority_Type.__name__ = "Integer32"
_DocsQosServiceClassPolicyRulePriority_Object = MibTableColumn
docsQosServiceClassPolicyRulePriority = _DocsQosServiceClassPolicyRulePriority_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 9, 1, 3),
    _DocsQosServiceClassPolicyRulePriority_Type()
)
docsQosServiceClassPolicyRulePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyRulePriority.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyRulePriority.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.1.3.5")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyRulePriority.setDescription("Service Class Policy rule priority for the entry.")
_DocsQosServiceClassPolicyStatus_Type = RowStatus
_DocsQosServiceClassPolicyStatus_Object = MibTableColumn
docsQosServiceClassPolicyStatus = _DocsQosServiceClassPolicyStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 9, 1, 4),
    _DocsQosServiceClassPolicyStatus_Type()
)
docsQosServiceClassPolicyStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassPolicyStatus.setDescription("Used to create or delete rows in this table. This object should not be deleted if it is reference by an entry in docsDevFilterPolicy. The reference should be deleted first.")
_DocsQosPHSTable_Object = MibTable
docsQosPHSTable = _DocsQosPHSTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10)
)
if mibBuilder.loadTexts:
    docsQosPHSTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSTable.setDescription("This table describes set of payload header suppression entries.")
_DocsQosPHSEntry_Object = MibTableRow
docsQosPHSEntry = _DocsQosPHSEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1)
)
docsQosPHSEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "DOCS-QOS-MIB", "docsQosServiceFlowId"),
    (0, "DOCS-QOS-MIB", "docsQosPktClassId"),
)
if mibBuilder.loadTexts:
    docsQosPHSEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSEntry.setDescription("A payload header suppression entry. The ifIndex is an ifType of docsCableMaclayer(127). The index docsQosServiceFlowId selects one service flow from the cable MAC layer interface. The docsQosPktClassId index matches an index of the docsQosPktClassTable. ")


class _DocsQosPHSField_Type(OctetString):
    """Custom type docsQosPHSField based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_DocsQosPHSField_Type.__name__ = "OctetString"
_DocsQosPHSField_Object = MibTableColumn
docsQosPHSField = _DocsQosPHSField_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1, 2),
    _DocsQosPHSField_Type()
)
docsQosPHSField.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPHSField.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSField.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.10.1")
if mibBuilder.loadTexts:
    docsQosPHSField.setDescription("Payload header suppression field defines the bytes of the header which must be suppressed/restored by the sending/receiving device. The number of octets in this object should be the same as the value of docsQosPHSSize.")


class _DocsQosPHSMask_Type(OctetString):
    """Custom type docsQosPHSMask based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_DocsQosPHSMask_Type.__name__ = "OctetString"
_DocsQosPHSMask_Object = MibTableColumn
docsQosPHSMask = _DocsQosPHSMask_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1, 3),
    _DocsQosPHSMask_Type()
)
docsQosPHSMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPHSMask.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSMask.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.10.3")
if mibBuilder.loadTexts:
    docsQosPHSMask.setDescription("Payload header suppression mask defines the bit mask which used in combination with the docsQosPHSField defines which bytes in header must be suppressed/restored by the sending or receiving device. Each bit of this bit mask corresponds to a byte in the docsQosPHSField, with the least significant bit corresponding to first byte of the docsQosPHSField. Each bit of the bit mask specifies whether of not the corresponding byte should be suppressed in the packet. A bit value of '1' indicates that the byte should be suppressed by the sending device and restored by the receiving device. A bit value of '0' indicates that the byte should not be suppressed by the sending device or restored by the receiving device. If the bit mask does not contain a bit for each byte in the docsQosPHSField then the bit mask is extended with bit values of '1' to be the necessary length.")


class _DocsQosPHSSize_Type(Integer32):
    """Custom type docsQosPHSSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_DocsQosPHSSize_Type.__name__ = "Integer32"
_DocsQosPHSSize_Object = MibTableColumn
docsQosPHSSize = _DocsQosPHSSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1, 4),
    _DocsQosPHSSize_Type()
)
docsQosPHSSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPHSSize.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSSize.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.10.4")
if mibBuilder.loadTexts:
    docsQosPHSSize.setDescription("Payload header suppression size specifies the number of bytes in the header to be suppressed and restored. The value of this object must match the number of bytes in the docsQosPHSField.")
_DocsQosPHSVerify_Type = TruthValue
_DocsQosPHSVerify_Object = MibTableColumn
docsQosPHSVerify = _DocsQosPHSVerify_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1, 5),
    _DocsQosPHSVerify_Type()
)
docsQosPHSVerify.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPHSVerify.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSVerify.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.10.5")
if mibBuilder.loadTexts:
    docsQosPHSVerify.setDescription("Payload header suppression verification value of 'true' the sender must verify docsQosPHSField is the same as what is contained in the packet to be suppressed.")


class _DocsQosPHSClassifierIndex_Type(Integer32):
    """Custom type docsQosPHSClassifierIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_DocsQosPHSClassifierIndex_Type.__name__ = "Integer32"
_DocsQosPHSClassifierIndex_Object = MibTableColumn
docsQosPHSClassifierIndex = _DocsQosPHSClassifierIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1, 6),
    _DocsQosPHSClassifierIndex_Type()
)
docsQosPHSClassifierIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPHSClassifierIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosPHSClassifierIndex.setDescription("This object is obsolete.")


class _DocsQosPHSIndex_Type(Integer32):
    """Custom type docsQosPHSIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_DocsQosPHSIndex_Type.__name__ = "Integer32"
_DocsQosPHSIndex_Object = MibTableColumn
docsQosPHSIndex = _DocsQosPHSIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 10, 1, 7),
    _DocsQosPHSIndex_Type()
)
docsQosPHSIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosPHSIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsQosPHSIndex.setReference("SP-RFIv1.1-I07-010829, Appendix C.2.2.10.2")
if mibBuilder.loadTexts:
    docsQosPHSIndex.setDescription("Payload header suppression index uniquely references the PHS rule for a given service flow.")
_DocsQosCmtsMacToSrvFlowTable_Object = MibTable
docsQosCmtsMacToSrvFlowTable = _DocsQosCmtsMacToSrvFlowTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 11)
)
if mibBuilder.loadTexts:
    docsQosCmtsMacToSrvFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    docsQosCmtsMacToSrvFlowTable.setDescription("This table provide for referencing the service flows associated with a particular cable modem. This allows for indexing into other docsQos tables that are indexed by docsQosServiceFlowId and ifIndex.")
_DocsQosCmtsMacToSrvFlowEntry_Object = MibTableRow
docsQosCmtsMacToSrvFlowEntry = _DocsQosCmtsMacToSrvFlowEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 11, 1)
)
docsQosCmtsMacToSrvFlowEntry.setIndexNames(
    (0, "DOCS-QOS-MIB", "docsQosCmtsCmMac"),
    (0, "DOCS-QOS-MIB", "docsQosCmtsServiceFlowId"),
)
if mibBuilder.loadTexts:
    docsQosCmtsMacToSrvFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsQosCmtsMacToSrvFlowEntry.setDescription("An entry is created by CMTS for each service flow connected to this CMTS.")
_DocsQosCmtsCmMac_Type = MacAddress
_DocsQosCmtsCmMac_Object = MibTableColumn
docsQosCmtsCmMac = _DocsQosCmtsCmMac_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 11, 1, 1),
    _DocsQosCmtsCmMac_Type()
)
docsQosCmtsCmMac.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosCmtsCmMac.setStatus("current")
if mibBuilder.loadTexts:
    docsQosCmtsCmMac.setDescription("The MAC address for the referenced CM.")


class _DocsQosCmtsServiceFlowId_Type(Unsigned32):
    """Custom type docsQosCmtsServiceFlowId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_DocsQosCmtsServiceFlowId_Type.__name__ = "Unsigned32"
_DocsQosCmtsServiceFlowId_Object = MibTableColumn
docsQosCmtsServiceFlowId = _DocsQosCmtsServiceFlowId_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 11, 1, 2),
    _DocsQosCmtsServiceFlowId_Type()
)
docsQosCmtsServiceFlowId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    docsQosCmtsServiceFlowId.setStatus("current")
if mibBuilder.loadTexts:
    docsQosCmtsServiceFlowId.setDescription("An index assigned to a service flow by CMTS.")
_DocsQosCmtsIfIndex_Type = InterfaceIndex
_DocsQosCmtsIfIndex_Object = MibTableColumn
docsQosCmtsIfIndex = _DocsQosCmtsIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 1, 11, 1, 3),
    _DocsQosCmtsIfIndex_Type()
)
docsQosCmtsIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsQosCmtsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    docsQosCmtsIfIndex.setDescription("The ifIndex of ifType docsCableMacLayter(127) on the CMTS that is connected to the Cable Modem.")
_DocsQosNotification_ObjectIdentity = ObjectIdentity
docsQosNotification = _DocsQosNotification_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 2)
)
_DocsQosConformance_ObjectIdentity = ObjectIdentity
docsQosConformance = _DocsQosConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3)
)
_DocsQosGroups_ObjectIdentity = ObjectIdentity
docsQosGroups = _DocsQosGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1)
)
_DocsQosCompliances_ObjectIdentity = ObjectIdentity
docsQosCompliances = _DocsQosCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 2)
)

# Managed Objects groups

docsQosBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 1)
)
docsQosBaseGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosPktClassDirection"),
        ("DOCS-QOS-MIB", "docsQosPktClassPriority"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpTosLow"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpTosHigh"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpTosMask"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpProtocol"),
        ("DOCS-QOS-MIB", "docsQosPktClassSourcePortStart"),
        ("DOCS-QOS-MIB", "docsQosPktClassSourcePortEnd"),
        ("DOCS-QOS-MIB", "docsQosPktClassDestPortStart"),
        ("DOCS-QOS-MIB", "docsQosPktClassDestPortEnd"),
        ("DOCS-QOS-MIB", "docsQosPktClassDestMacAddr"),
        ("DOCS-QOS-MIB", "docsQosPktClassDestMacMask"),
        ("DOCS-QOS-MIB", "docsQosPktClassSourceMacAddr"),
        ("DOCS-QOS-MIB", "docsQosPktClassEnetProtocolType"),
        ("DOCS-QOS-MIB", "docsQosPktClassEnetProtocol"),
        ("DOCS-QOS-MIB", "docsQosPktClassUserPriLow"),
        ("DOCS-QOS-MIB", "docsQosPktClassUserPriHigh"),
        ("DOCS-QOS-MIB", "docsQosPktClassVlanId"),
        ("DOCS-QOS-MIB", "docsQosPktClassState"),
        ("DOCS-QOS-MIB", "docsQosPktClassPkts"),
        ("DOCS-QOS-MIB", "docsQosPktClassBitMap"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetSourceAddrType"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetSourceAddr"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetSourceMaskType"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetSourceMask"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetDestAddrType"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetDestAddr"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetDestMaskType"),
        ("DOCS-QOS-MIB", "docsQosPktClassInetDestMask"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowSID"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowDirection"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowPrimary"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowPkts"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowOctets"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowTimeCreated"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowTimeActive"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowPHSUnknowns"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowPolicedDropPkts"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowPolicedDelayPkts"),
        ("DOCS-QOS-MIB", "docsQosDSAReqs"),
        ("DOCS-QOS-MIB", "docsQosDSARsps"),
        ("DOCS-QOS-MIB", "docsQosDSAAcks"),
        ("DOCS-QOS-MIB", "docsQosDSCReqs"),
        ("DOCS-QOS-MIB", "docsQosDSCRsps"),
        ("DOCS-QOS-MIB", "docsQosDSCAcks"),
        ("DOCS-QOS-MIB", "docsQosDSDReqs"),
        ("DOCS-QOS-MIB", "docsQosDSDRsps"),
        ("DOCS-QOS-MIB", "docsQosDynamicAdds"),
        ("DOCS-QOS-MIB", "docsQosDynamicAddFails"),
        ("DOCS-QOS-MIB", "docsQosDynamicChanges"),
        ("DOCS-QOS-MIB", "docsQosDynamicChangeFails"),
        ("DOCS-QOS-MIB", "docsQosDynamicDeletes"),
        ("DOCS-QOS-MIB", "docsQosDynamicDeleteFails"),
        ("DOCS-QOS-MIB", "docsQosDCCReqs"),
        ("DOCS-QOS-MIB", "docsQosDCCRsps"),
        ("DOCS-QOS-MIB", "docsQosDCCAcks"),
        ("DOCS-QOS-MIB", "docsQosDCCs"),
        ("DOCS-QOS-MIB", "docsQosDCCFails"),
        ("DOCS-QOS-MIB", "docsQosPHSField"),
        ("DOCS-QOS-MIB", "docsQosPHSMask"),
        ("DOCS-QOS-MIB", "docsQosPHSSize"),
        ("DOCS-QOS-MIB", "docsQosPHSVerify"),
        ("DOCS-QOS-MIB", "docsQosPHSIndex"))
)
if mibBuilder.loadTexts:
    docsQosBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsQosBaseGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems.")

docsQosParamSetGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 2)
)
docsQosParamSetGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosParamSetServiceClassName"),
        ("DOCS-QOS-MIB", "docsQosParamSetPriority"),
        ("DOCS-QOS-MIB", "docsQosParamSetMaxTrafficRate"),
        ("DOCS-QOS-MIB", "docsQosParamSetMaxTrafficBurst"),
        ("DOCS-QOS-MIB", "docsQosParamSetMinReservedRate"),
        ("DOCS-QOS-MIB", "docsQosParamSetMinReservedPkt"),
        ("DOCS-QOS-MIB", "docsQosParamSetActiveTimeout"),
        ("DOCS-QOS-MIB", "docsQosParamSetAdmittedTimeout"),
        ("DOCS-QOS-MIB", "docsQosParamSetMaxConcatBurst"),
        ("DOCS-QOS-MIB", "docsQosParamSetSchedulingType"),
        ("DOCS-QOS-MIB", "docsQosParamSetNomPollInterval"),
        ("DOCS-QOS-MIB", "docsQosParamSetTolPollJitter"),
        ("DOCS-QOS-MIB", "docsQosParamSetUnsolicitGrantSize"),
        ("DOCS-QOS-MIB", "docsQosParamSetNomGrantInterval"),
        ("DOCS-QOS-MIB", "docsQosParamSetTolGrantJitter"),
        ("DOCS-QOS-MIB", "docsQosParamSetGrantsPerInterval"),
        ("DOCS-QOS-MIB", "docsQosParamSetTosAndMask"),
        ("DOCS-QOS-MIB", "docsQosParamSetTosOrMask"),
        ("DOCS-QOS-MIB", "docsQosParamSetMaxLatency"),
        ("DOCS-QOS-MIB", "docsQosParamSetRequestPolicyOct"),
        ("DOCS-QOS-MIB", "docsQosParamSetBitMap"))
)
if mibBuilder.loadTexts:
    docsQosParamSetGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsQosParamSetGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems for QOS parameter sets.")

docsQosCmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 3)
)
docsQosCmtsGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosUpstreamFragments"),
        ("DOCS-QOS-MIB", "docsQosUpstreamFragDiscards"),
        ("DOCS-QOS-MIB", "docsQosUpstreamConcatBursts"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogIfIndex"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogSFID"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogCmMac"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogPkts"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogOctets"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogTimeDeleted"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogTimeCreated"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogTimeActive"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogDirection"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogPrimary"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogServiceClassName"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogPolicedDropPkts"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogPolicedDelayPkts"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowLogControl"),
        ("DOCS-QOS-MIB", "docsQosCmtsIfIndex"))
)
if mibBuilder.loadTexts:
    docsQosCmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsQosCmtsGroup.setDescription("Mandatory group of objects implemented only in the CMTS.")

docsQosSrvClassPolicyGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 4)
)
docsQosSrvClassPolicyGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosServiceClassPolicyName"),
        ("DOCS-QOS-MIB", "docsQosServiceClassPolicyRulePriority"),
        ("DOCS-QOS-MIB", "docsQosServiceClassPolicyStatus"))
)
if mibBuilder.loadTexts:
    docsQosSrvClassPolicyGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsQosSrvClassPolicyGroup.setDescription("Group of objects implemented in both Cable Modems and Cable Modem Termination Systems when supporting policy based service flows.")

docsQosServiceClassGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 5)
)
docsQosServiceClassGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosServiceClassStatus"),
        ("DOCS-QOS-MIB", "docsQosServiceClassPriority"),
        ("DOCS-QOS-MIB", "docsQosServiceClassMaxTrafficRate"),
        ("DOCS-QOS-MIB", "docsQosServiceClassMaxTrafficBurst"),
        ("DOCS-QOS-MIB", "docsQosServiceClassMinReservedRate"),
        ("DOCS-QOS-MIB", "docsQosServiceClassMinReservedPkt"),
        ("DOCS-QOS-MIB", "docsQosServiceClassMaxConcatBurst"),
        ("DOCS-QOS-MIB", "docsQosServiceClassNomPollInterval"),
        ("DOCS-QOS-MIB", "docsQosServiceClassTolPollJitter"),
        ("DOCS-QOS-MIB", "docsQosServiceClassUnsolicitGrantSize"),
        ("DOCS-QOS-MIB", "docsQosServiceClassNomGrantInterval"),
        ("DOCS-QOS-MIB", "docsQosServiceClassTolGrantJitter"),
        ("DOCS-QOS-MIB", "docsQosServiceClassGrantsPerInterval"),
        ("DOCS-QOS-MIB", "docsQosServiceClassMaxLatency"),
        ("DOCS-QOS-MIB", "docsQosServiceClassActiveTimeout"),
        ("DOCS-QOS-MIB", "docsQosServiceClassAdmittedTimeout"),
        ("DOCS-QOS-MIB", "docsQosServiceClassSchedulingType"),
        ("DOCS-QOS-MIB", "docsQosServiceClassRequestPolicy"),
        ("DOCS-QOS-MIB", "docsQosServiceClassTosAndMask"),
        ("DOCS-QOS-MIB", "docsQosServiceClassTosOrMask"),
        ("DOCS-QOS-MIB", "docsQosServiceClassDirection"))
)
if mibBuilder.loadTexts:
    docsQosServiceClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsQosServiceClassGroup.setDescription("The docsQosServiceClassTable objects. If a CMTS implements expansion of Service Class Names in a QOS Parameter Set, this group is mandatory on the CMTS. If the CMTS does not support Service Class Names, this group may be unimplemented in the CMTS. This group is not implemented on the CM. ")

docsQosDeprecatedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 6)
)
docsQosDeprecatedGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosPktClassIpSourceAddr"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpSourceMask"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpDestAddr"),
        ("DOCS-QOS-MIB", "docsQosPktClassIpDestMask"))
)
if mibBuilder.loadTexts:
    docsQosDeprecatedGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    docsQosDeprecatedGroup.setDescription("This is a collection of deprecated DOCS-QOS-MIB objects.")

docsQosObsoleteGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 1, 7)
)
docsQosObsoleteGroup.setObjects(
      *(("DOCS-QOS-MIB", "docsQosPktClassUserPriApplies"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowProvisionedParamSetIndex"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowAdmittedParamSetIndex"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowActiveParamSetIndex"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowActiveTimeout"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowAdmittedTimeout"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowSchedulingType"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowRequestPolicy"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowTosAndMask"),
        ("DOCS-QOS-MIB", "docsQosServiceFlowTosOrMask"),
        ("DOCS-QOS-MIB", "docsQosServiceClassParamSetIndex"),
        ("DOCS-QOS-MIB", "docsQosPHSClassifierIndex"))
)
if mibBuilder.loadTexts:
    docsQosObsoleteGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    docsQosObsoleteGroup.setDescription("This is a collection of obsolete DOCS-QOS-MIB objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsQosCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 127, 7, 3, 2, 1)
)
docsQosCompliance.setObjects(
      *(("DOCS-QOS-MIB", "docsQosBaseGroup"),
        ("DOCS-QOS-MIB", "docsQosCmtsGroup"),
        ("DOCS-QOS-MIB", "docsQosParamSetGroup"),
        ("DOCS-QOS-MIB", "docsQosSrvClassPolicyGroup"),
        ("DOCS-QOS-MIB", "docsQosServiceClassGroup"))
)
if mibBuilder.loadTexts:
    docsQosCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsQosCompliance.setDescription("The compliance statement for MCNS Cable Modems and Cable Modem Termination Systems that implement DOCSIS Service Flows.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-QOS-MIB",
    **{"IfDirection": IfDirection,
       "BitRate": BitRate,
       "SchedulingType": SchedulingType,
       "docsQosMIB": docsQosMIB,
       "docsQosMIBObjects": docsQosMIBObjects,
       "docsQosPktClassTable": docsQosPktClassTable,
       "docsQosPktClassEntry": docsQosPktClassEntry,
       "docsQosPktClassId": docsQosPktClassId,
       "docsQosPktClassDirection": docsQosPktClassDirection,
       "docsQosPktClassPriority": docsQosPktClassPriority,
       "docsQosPktClassIpTosLow": docsQosPktClassIpTosLow,
       "docsQosPktClassIpTosHigh": docsQosPktClassIpTosHigh,
       "docsQosPktClassIpTosMask": docsQosPktClassIpTosMask,
       "docsQosPktClassIpProtocol": docsQosPktClassIpProtocol,
       "docsQosPktClassIpSourceAddr": docsQosPktClassIpSourceAddr,
       "docsQosPktClassIpSourceMask": docsQosPktClassIpSourceMask,
       "docsQosPktClassIpDestAddr": docsQosPktClassIpDestAddr,
       "docsQosPktClassIpDestMask": docsQosPktClassIpDestMask,
       "docsQosPktClassSourcePortStart": docsQosPktClassSourcePortStart,
       "docsQosPktClassSourcePortEnd": docsQosPktClassSourcePortEnd,
       "docsQosPktClassDestPortStart": docsQosPktClassDestPortStart,
       "docsQosPktClassDestPortEnd": docsQosPktClassDestPortEnd,
       "docsQosPktClassDestMacAddr": docsQosPktClassDestMacAddr,
       "docsQosPktClassDestMacMask": docsQosPktClassDestMacMask,
       "docsQosPktClassSourceMacAddr": docsQosPktClassSourceMacAddr,
       "docsQosPktClassEnetProtocolType": docsQosPktClassEnetProtocolType,
       "docsQosPktClassEnetProtocol": docsQosPktClassEnetProtocol,
       "docsQosPktClassUserPriApplies": docsQosPktClassUserPriApplies,
       "docsQosPktClassUserPriLow": docsQosPktClassUserPriLow,
       "docsQosPktClassUserPriHigh": docsQosPktClassUserPriHigh,
       "docsQosPktClassVlanId": docsQosPktClassVlanId,
       "docsQosPktClassState": docsQosPktClassState,
       "docsQosPktClassPkts": docsQosPktClassPkts,
       "docsQosPktClassBitMap": docsQosPktClassBitMap,
       "docsQosPktClassInetSourceAddrType": docsQosPktClassInetSourceAddrType,
       "docsQosPktClassInetSourceAddr": docsQosPktClassInetSourceAddr,
       "docsQosPktClassInetSourceMaskType": docsQosPktClassInetSourceMaskType,
       "docsQosPktClassInetSourceMask": docsQosPktClassInetSourceMask,
       "docsQosPktClassInetDestAddrType": docsQosPktClassInetDestAddrType,
       "docsQosPktClassInetDestAddr": docsQosPktClassInetDestAddr,
       "docsQosPktClassInetDestMaskType": docsQosPktClassInetDestMaskType,
       "docsQosPktClassInetDestMask": docsQosPktClassInetDestMask,
       "docsQosParamSetTable": docsQosParamSetTable,
       "docsQosParamSetEntry": docsQosParamSetEntry,
       "docsQosParamSetServiceClassName": docsQosParamSetServiceClassName,
       "docsQosParamSetPriority": docsQosParamSetPriority,
       "docsQosParamSetMaxTrafficRate": docsQosParamSetMaxTrafficRate,
       "docsQosParamSetMaxTrafficBurst": docsQosParamSetMaxTrafficBurst,
       "docsQosParamSetMinReservedRate": docsQosParamSetMinReservedRate,
       "docsQosParamSetMinReservedPkt": docsQosParamSetMinReservedPkt,
       "docsQosParamSetActiveTimeout": docsQosParamSetActiveTimeout,
       "docsQosParamSetAdmittedTimeout": docsQosParamSetAdmittedTimeout,
       "docsQosParamSetMaxConcatBurst": docsQosParamSetMaxConcatBurst,
       "docsQosParamSetSchedulingType": docsQosParamSetSchedulingType,
       "docsQosParamSetNomPollInterval": docsQosParamSetNomPollInterval,
       "docsQosParamSetTolPollJitter": docsQosParamSetTolPollJitter,
       "docsQosParamSetUnsolicitGrantSize": docsQosParamSetUnsolicitGrantSize,
       "docsQosParamSetNomGrantInterval": docsQosParamSetNomGrantInterval,
       "docsQosParamSetTolGrantJitter": docsQosParamSetTolGrantJitter,
       "docsQosParamSetGrantsPerInterval": docsQosParamSetGrantsPerInterval,
       "docsQosParamSetTosAndMask": docsQosParamSetTosAndMask,
       "docsQosParamSetTosOrMask": docsQosParamSetTosOrMask,
       "docsQosParamSetMaxLatency": docsQosParamSetMaxLatency,
       "docsQosParamSetType": docsQosParamSetType,
       "docsQosParamSetRequestPolicyOct": docsQosParamSetRequestPolicyOct,
       "docsQosParamSetBitMap": docsQosParamSetBitMap,
       "docsQosServiceFlowTable": docsQosServiceFlowTable,
       "docsQosServiceFlowEntry": docsQosServiceFlowEntry,
       "docsQosServiceFlowId": docsQosServiceFlowId,
       "docsQosServiceFlowProvisionedParamSetIndex": docsQosServiceFlowProvisionedParamSetIndex,
       "docsQosServiceFlowAdmittedParamSetIndex": docsQosServiceFlowAdmittedParamSetIndex,
       "docsQosServiceFlowActiveParamSetIndex": docsQosServiceFlowActiveParamSetIndex,
       "docsQosServiceFlowSID": docsQosServiceFlowSID,
       "docsQosServiceFlowDirection": docsQosServiceFlowDirection,
       "docsQosServiceFlowPrimary": docsQosServiceFlowPrimary,
       "docsQosServiceFlowActiveTimeout": docsQosServiceFlowActiveTimeout,
       "docsQosServiceFlowAdmittedTimeout": docsQosServiceFlowAdmittedTimeout,
       "docsQosServiceFlowSchedulingType": docsQosServiceFlowSchedulingType,
       "docsQosServiceFlowRequestPolicy": docsQosServiceFlowRequestPolicy,
       "docsQosServiceFlowTosAndMask": docsQosServiceFlowTosAndMask,
       "docsQosServiceFlowTosOrMask": docsQosServiceFlowTosOrMask,
       "docsQosServiceFlowStatsTable": docsQosServiceFlowStatsTable,
       "docsQosServiceFlowStatsEntry": docsQosServiceFlowStatsEntry,
       "docsQosServiceFlowPkts": docsQosServiceFlowPkts,
       "docsQosServiceFlowOctets": docsQosServiceFlowOctets,
       "docsQosServiceFlowTimeCreated": docsQosServiceFlowTimeCreated,
       "docsQosServiceFlowTimeActive": docsQosServiceFlowTimeActive,
       "docsQosServiceFlowPHSUnknowns": docsQosServiceFlowPHSUnknowns,
       "docsQosServiceFlowPolicedDropPkts": docsQosServiceFlowPolicedDropPkts,
       "docsQosServiceFlowPolicedDelayPkts": docsQosServiceFlowPolicedDelayPkts,
       "docsQosUpstreamStatsTable": docsQosUpstreamStatsTable,
       "docsQosUpstreamStatsEntry": docsQosUpstreamStatsEntry,
       "docsQosSID": docsQosSID,
       "docsQosUpstreamFragments": docsQosUpstreamFragments,
       "docsQosUpstreamFragDiscards": docsQosUpstreamFragDiscards,
       "docsQosUpstreamConcatBursts": docsQosUpstreamConcatBursts,
       "docsQosDynamicServiceStatsTable": docsQosDynamicServiceStatsTable,
       "docsQosDynamicServiceStatsEntry": docsQosDynamicServiceStatsEntry,
       "docsQosIfDirection": docsQosIfDirection,
       "docsQosDSAReqs": docsQosDSAReqs,
       "docsQosDSARsps": docsQosDSARsps,
       "docsQosDSAAcks": docsQosDSAAcks,
       "docsQosDSCReqs": docsQosDSCReqs,
       "docsQosDSCRsps": docsQosDSCRsps,
       "docsQosDSCAcks": docsQosDSCAcks,
       "docsQosDSDReqs": docsQosDSDReqs,
       "docsQosDSDRsps": docsQosDSDRsps,
       "docsQosDynamicAdds": docsQosDynamicAdds,
       "docsQosDynamicAddFails": docsQosDynamicAddFails,
       "docsQosDynamicChanges": docsQosDynamicChanges,
       "docsQosDynamicChangeFails": docsQosDynamicChangeFails,
       "docsQosDynamicDeletes": docsQosDynamicDeletes,
       "docsQosDynamicDeleteFails": docsQosDynamicDeleteFails,
       "docsQosDCCReqs": docsQosDCCReqs,
       "docsQosDCCRsps": docsQosDCCRsps,
       "docsQosDCCAcks": docsQosDCCAcks,
       "docsQosDCCs": docsQosDCCs,
       "docsQosDCCFails": docsQosDCCFails,
       "docsQosDCCRspDeparts": docsQosDCCRspDeparts,
       "docsQosDCCRspArrives": docsQosDCCRspArrives,
       "docsQosServiceFlowLogTable": docsQosServiceFlowLogTable,
       "docsQosServiceFlowLogEntry": docsQosServiceFlowLogEntry,
       "docsQosServiceFlowLogIndex": docsQosServiceFlowLogIndex,
       "docsQosServiceFlowLogIfIndex": docsQosServiceFlowLogIfIndex,
       "docsQosServiceFlowLogSFID": docsQosServiceFlowLogSFID,
       "docsQosServiceFlowLogCmMac": docsQosServiceFlowLogCmMac,
       "docsQosServiceFlowLogPkts": docsQosServiceFlowLogPkts,
       "docsQosServiceFlowLogOctets": docsQosServiceFlowLogOctets,
       "docsQosServiceFlowLogTimeDeleted": docsQosServiceFlowLogTimeDeleted,
       "docsQosServiceFlowLogTimeCreated": docsQosServiceFlowLogTimeCreated,
       "docsQosServiceFlowLogTimeActive": docsQosServiceFlowLogTimeActive,
       "docsQosServiceFlowLogDirection": docsQosServiceFlowLogDirection,
       "docsQosServiceFlowLogPrimary": docsQosServiceFlowLogPrimary,
       "docsQosServiceFlowLogServiceClassName": docsQosServiceFlowLogServiceClassName,
       "docsQosServiceFlowLogPolicedDropPkts": docsQosServiceFlowLogPolicedDropPkts,
       "docsQosServiceFlowLogPolicedDelayPkts": docsQosServiceFlowLogPolicedDelayPkts,
       "docsQosServiceFlowLogControl": docsQosServiceFlowLogControl,
       "docsQosServiceClassTable": docsQosServiceClassTable,
       "docsQosServiceClassEntry": docsQosServiceClassEntry,
       "docsQosServiceClassName": docsQosServiceClassName,
       "docsQosServiceClassParamSetIndex": docsQosServiceClassParamSetIndex,
       "docsQosServiceClassStatus": docsQosServiceClassStatus,
       "docsQosServiceClassPriority": docsQosServiceClassPriority,
       "docsQosServiceClassMaxTrafficRate": docsQosServiceClassMaxTrafficRate,
       "docsQosServiceClassMaxTrafficBurst": docsQosServiceClassMaxTrafficBurst,
       "docsQosServiceClassMinReservedRate": docsQosServiceClassMinReservedRate,
       "docsQosServiceClassMinReservedPkt": docsQosServiceClassMinReservedPkt,
       "docsQosServiceClassMaxConcatBurst": docsQosServiceClassMaxConcatBurst,
       "docsQosServiceClassNomPollInterval": docsQosServiceClassNomPollInterval,
       "docsQosServiceClassTolPollJitter": docsQosServiceClassTolPollJitter,
       "docsQosServiceClassUnsolicitGrantSize": docsQosServiceClassUnsolicitGrantSize,
       "docsQosServiceClassNomGrantInterval": docsQosServiceClassNomGrantInterval,
       "docsQosServiceClassTolGrantJitter": docsQosServiceClassTolGrantJitter,
       "docsQosServiceClassGrantsPerInterval": docsQosServiceClassGrantsPerInterval,
       "docsQosServiceClassMaxLatency": docsQosServiceClassMaxLatency,
       "docsQosServiceClassActiveTimeout": docsQosServiceClassActiveTimeout,
       "docsQosServiceClassAdmittedTimeout": docsQosServiceClassAdmittedTimeout,
       "docsQosServiceClassSchedulingType": docsQosServiceClassSchedulingType,
       "docsQosServiceClassRequestPolicy": docsQosServiceClassRequestPolicy,
       "docsQosServiceClassTosAndMask": docsQosServiceClassTosAndMask,
       "docsQosServiceClassTosOrMask": docsQosServiceClassTosOrMask,
       "docsQosServiceClassDirection": docsQosServiceClassDirection,
       "docsQosServiceClassPolicyTable": docsQosServiceClassPolicyTable,
       "docsQosServiceClassPolicyEntry": docsQosServiceClassPolicyEntry,
       "docsQosServiceClassPolicyIndex": docsQosServiceClassPolicyIndex,
       "docsQosServiceClassPolicyName": docsQosServiceClassPolicyName,
       "docsQosServiceClassPolicyRulePriority": docsQosServiceClassPolicyRulePriority,
       "docsQosServiceClassPolicyStatus": docsQosServiceClassPolicyStatus,
       "docsQosPHSTable": docsQosPHSTable,
       "docsQosPHSEntry": docsQosPHSEntry,
       "docsQosPHSField": docsQosPHSField,
       "docsQosPHSMask": docsQosPHSMask,
       "docsQosPHSSize": docsQosPHSSize,
       "docsQosPHSVerify": docsQosPHSVerify,
       "docsQosPHSClassifierIndex": docsQosPHSClassifierIndex,
       "docsQosPHSIndex": docsQosPHSIndex,
       "docsQosCmtsMacToSrvFlowTable": docsQosCmtsMacToSrvFlowTable,
       "docsQosCmtsMacToSrvFlowEntry": docsQosCmtsMacToSrvFlowEntry,
       "docsQosCmtsCmMac": docsQosCmtsCmMac,
       "docsQosCmtsServiceFlowId": docsQosCmtsServiceFlowId,
       "docsQosCmtsIfIndex": docsQosCmtsIfIndex,
       "docsQosNotification": docsQosNotification,
       "docsQosConformance": docsQosConformance,
       "docsQosGroups": docsQosGroups,
       "docsQosBaseGroup": docsQosBaseGroup,
       "docsQosParamSetGroup": docsQosParamSetGroup,
       "docsQosCmtsGroup": docsQosCmtsGroup,
       "docsQosSrvClassPolicyGroup": docsQosSrvClassPolicyGroup,
       "docsQosServiceClassGroup": docsQosServiceClassGroup,
       "docsQosDeprecatedGroup": docsQosDeprecatedGroup,
       "docsQosObsoleteGroup": docsQosObsoleteGroup,
       "docsQosCompliances": docsQosCompliances,
       "docsQosCompliance": docsQosCompliance}
)
