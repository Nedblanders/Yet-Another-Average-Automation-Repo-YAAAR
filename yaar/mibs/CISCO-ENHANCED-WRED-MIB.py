# SNMP MIB module (CISCO-ENHANCED-WRED-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENHANCED-WRED-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:55 2026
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

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "entPhysicalIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoEnhancedWredMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222)
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredMIB.setRevisions(
        ("2001-12-21 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoEnhancedWredMIB.setLastUpdated("200112210000Z")
if mibBuilder.loadTexts:
    ciscoEnhancedWredMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnhancedWredMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-wredmib@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnhancedWredMIB.setDescription("Cisco WRED MIB - Overview Cisco Weighted Random Early Detection/Drop (WRED) is a method which avoids traffic congestion on an output interface. Congestion is detected by computing the average output queue size against queue thresholds, which can be configured either per IP precedence or differentiated services code point (DSCP) based. WRED support are on the IP fast switching and IP flow switching only. It does not apply to IP process switching. The purpose of this MIB is to provide Weighted Random Early Detection/Drop packet configuration and packet filtering information. This MIB provides the WRED information about the transmit (Tx) side and receive (Rx) side of the modules, for the managed systems that support WRED on both transmit side and receive side.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CewredQueueNumber(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An unique value, for each distributed round robin queue in the managed system."


class CewredRedMechanism(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("precedence", 1),
          ("dscp", 2))
    )

    if mibBuilder.loadTexts:
        description = "This denotes the Random Early Detection mechanisms to be used by WRED. The possible mechanisms are as follows: precedence Based on IP precedence dscp Based on DSCP values "


class CewredRedProfile(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A value which identifies the mapping between the precedence or DSCP value to a Random Early Detection profile."


class CewredIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An unique value, greater than zero, which identifies unique entry in cewredConfigGlobTable."


# MIB Managed Objects in the order of their OIDs

_CewredMIBNotifications_ObjectIdentity = ObjectIdentity
cewredMIBNotifications = _CewredMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 0)
)
_CiscoEnhancedWredMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEnhancedWredMIBObjects = _CiscoEnhancedWredMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1)
)
_CewredTx_ObjectIdentity = ObjectIdentity
cewredTx = _CewredTx_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 1)
)
_CewredTxTable_Object = MibTable
cewredTxTable = _CewredTxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cewredTxTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredTxTable.setDescription("This table contains the mapping entries that associate WRED configuration with an egress interface. This table is used for creating or modifying or retrieving transmit side WRED information.")
_CewredTxEntry_Object = MibTableRow
cewredTxEntry = _CewredTxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 1, 1, 1)
)
cewredTxEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cewredTxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredTxEntry.setDescription("Entries used for providing transmit side WRED information. If this entry got deleted, the corresponding cewredConfigGlobIndex (identified by cewredTxValue) associated entry in cewredConfigGlobTable is also deleted. If a entry corresponding to the value of cewredTxValue does not exist in the cewredConfigGlobTable, the value of cewredTxValue can be (re)used as an index to create a new entry in the cewredConfigGlobTable for building association between this mapping table and the cewredConfigGlobTable.")
_CewredTxValue_Type = CewredIndex
_CewredTxValue_Object = MibTableColumn
cewredTxValue = _CewredTxValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 1, 1, 1, 1),
    _CewredTxValue_Type()
)
cewredTxValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredTxValue.setStatus("current")
if mibBuilder.loadTexts:
    cewredTxValue.setDescription("This object specifies the value of cewredConfigGlobIndex which associates the WRED configuration with ifIndex associated egress interface. This value can not be modified when cewredTxRowStatus is active(1). The value of this object must not be same as the values of the following objects: cewredRxIfValue, cewredRxValue, cewredRxMulticastValue. ")
_CewredTxRowStatus_Type = RowStatus
_CewredTxRowStatus_Object = MibTableColumn
cewredTxRowStatus = _CewredTxRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 1, 1, 1, 2),
    _CewredTxRowStatus_Type()
)
cewredTxRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredTxRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewredTxRowStatus.setDescription("The status of this conceptual row. This object is used for creating, modifying and deleting entries in the cewredTxTable.")
_CewredRx_ObjectIdentity = ObjectIdentity
cewredRx = _CewredRx_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2)
)
_CewredRxIfTable_Object = MibTable
cewredRxIfTable = _CewredRxIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cewredRxIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxIfTable.setDescription("This table contains the mapping entries that associate WRED configuration with a source module and destination interface combination.")
_CewredRxIfEntry_Object = MibTableRow
cewredRxIfEntry = _CewredRxIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 1, 1)
)
cewredRxIfEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cewredRxIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxIfEntry.setDescription("Entries containing the mapping that associate the receive side WRED configuration to the physical entity of type PhysicalClass module(9) which supports WRED with per interface queueing on the receive side. If this entry got deleted, the corresponding cewredConfigGlobIndex (identified by cewredRxIfValue) associated entry in cewredConfigGlobTable is also deleted. If a entry corresponding to the value of cewredRxIfValue does not exist in the cewredConfigGlobTable, the value of cewredRxIfValue can be (re)used as an index to create a new entry in the cewredConfigGlobTable for building association between this mapping table and the cewredConfigGlobTable.")
_CewredRxIfValue_Type = CewredIndex
_CewredRxIfValue_Object = MibTableColumn
cewredRxIfValue = _CewredRxIfValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 1, 1, 1),
    _CewredRxIfValue_Type()
)
cewredRxIfValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredRxIfValue.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxIfValue.setDescription("This object specifies the value of cewredConfigGlobIndex which associates the WRED configuration with the source module (identified by entPhysicalIndex) and destination interface (identified by the ifIndex) combination.This value can't be modified when cewredRxRowStatus is active(1). The value of this object must not be same as the values of the following objects: cewredTxValue, cewredRxValue, cewredRxMulticastValue. ")
_CewredRxIfRowStatus_Type = RowStatus
_CewredRxIfRowStatus_Object = MibTableColumn
cewredRxIfRowStatus = _CewredRxIfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 1, 1, 2),
    _CewredRxIfRowStatus_Type()
)
cewredRxIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredRxIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxIfRowStatus.setDescription("The status of this conceptual row. This object is used for creating, modifying and deleting entries in the cewredRxIfTable.")
_CewredRxTable_Object = MibTable
cewredRxTable = _CewredRxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cewredRxTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxTable.setDescription("This table contains the mapping entries that associate WRED configuration with a source module and destination module combination.")
_CewredRxEntry_Object = MibTableRow
cewredRxEntry = _CewredRxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 2, 1)
)
cewredRxEntry.setIndexNames(
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredRxSourceId"),
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredRxDestId"),
)
if mibBuilder.loadTexts:
    cewredRxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxEntry.setDescription("Entries containing the mapping that associate the receive side WRED configuration to the physical entity of type PhysicalClass module(9) which supports WRED with per module queueing on the receive side. If this entry got deleted, the corresponding cewredConfigGlobIndex (identified by cewredRxValue) associated entry in cewredConfigGlobTable is also deleted. If a entry corresponding to the value of cewredRxValue does not exist in the cewredConfigGlobTable, the value of cewredRxValue can be (re)used as an index to create a new entry in the cewredConfigGlobTable for building association between this mapping table and the cewredConfigGlobTable.")
_CewredRxSourceId_Type = PhysicalIndex
_CewredRxSourceId_Object = MibTableColumn
cewredRxSourceId = _CewredRxSourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 2, 1, 1),
    _CewredRxSourceId_Type()
)
cewredRxSourceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewredRxSourceId.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxSourceId.setDescription("The entPhysicalIndex of the source module, supporting per module queueing on receive side to which WRED configuration was attached.")
_CewredRxDestId_Type = PhysicalIndex
_CewredRxDestId_Object = MibTableColumn
cewredRxDestId = _CewredRxDestId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 2, 1, 2),
    _CewredRxDestId_Type()
)
cewredRxDestId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewredRxDestId.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxDestId.setDescription("On the receive side, WRED configuration is applied on the traffic going from a source module to a destination module. This object represents the entPhysicalIndex of the destination module where source module is being represented by cewredRxSourceId.")
_CewredRxValue_Type = CewredIndex
_CewredRxValue_Object = MibTableColumn
cewredRxValue = _CewredRxValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 2, 1, 3),
    _CewredRxValue_Type()
)
cewredRxValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredRxValue.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxValue.setDescription("This object specifies the value which can be used by cewredConfigGlobIndex object, which associates WRED configuration with the source module (identified by cewredRxSourceId) and destination module (identified by cewredRxDestId) combination. This value can't be modified when cewredRxRowStatus is active(1). The value of this object must not be same as the values of the following objects: cewredTxValue, cewredRxIfValue, cewredRxMulticastValue. ")
_CewredRxRowStatus_Type = RowStatus
_CewredRxRowStatus_Object = MibTableColumn
cewredRxRowStatus = _CewredRxRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 2, 1, 4),
    _CewredRxRowStatus_Type()
)
cewredRxRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredRxRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxRowStatus.setDescription("The status of this conceptual row. This object is used for creating, modifying and deleting entries in the cewredRxTable.")
_CewredRxMulticastTable_Object = MibTable
cewredRxMulticastTable = _CewredRxMulticastTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cewredRxMulticastTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxMulticastTable.setDescription("This table contains the mapping entries that associate WRED configuration on the multicast traffic of a module on the receive side.")
_CewredRxMulticastEntry_Object = MibTableRow
cewredRxMulticastEntry = _CewredRxMulticastEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 3, 1)
)
cewredRxMulticastEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cewredRxMulticastEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxMulticastEntry.setDescription("Entries used to provide WRED information for the physical entities of type PhysicalClass module(9) that support WRED on multicast traffic on the receive side. If this entry got deleted, the corresponding cewredConfigGlobIndex (identified by cewredRxMulticastValue) associated entry in cewredConfigGlobTable is also deleted. If a entry corresponding to the value of cewredRxMulticastValue does not exist in the cewredConfigGlobTable, the value of cewredRxMulticastValue can be (re)used as an index to create a new entry in the cewredConfigGlobTable for building association between this mapping table and the cewredConfigGlobTable.")
_CewredRxMulticastValue_Type = CewredIndex
_CewredRxMulticastValue_Object = MibTableColumn
cewredRxMulticastValue = _CewredRxMulticastValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 3, 1, 1),
    _CewredRxMulticastValue_Type()
)
cewredRxMulticastValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredRxMulticastValue.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxMulticastValue.setDescription("This object specifies the value which can be used by cewredConfigGlobIndex object, which associates WRED configuration on the multicast traffic of the source module (identified by entPhysicalIndex) on the receive side. This value can't be modified when cewredRxMulticastRowStatus is active(1). The value of this object must not be same as the values of the following objects: cewredTxValue, cewredRxIfValue, cewredRxValue. ")
_CewredRxMulticastRowStatus_Type = RowStatus
_CewredRxMulticastRowStatus_Object = MibTableColumn
cewredRxMulticastRowStatus = _CewredRxMulticastRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 2, 3, 1, 2),
    _CewredRxMulticastRowStatus_Type()
)
cewredRxMulticastRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredRxMulticastRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewredRxMulticastRowStatus.setDescription("The status of this conceptual row. This object is used for creating, modifying and deleting entries in the cewredRxMulticastTable.")
_CewredConfig_ObjectIdentity = ObjectIdentity
cewredConfig = _CewredConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3)
)
_CewredConfigGlobTable_Object = MibTable
cewredConfigGlobTable = _CewredConfigGlobTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cewredConfigGlobTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobTable.setDescription("A table of WRED global configuration variables.")
_CewredConfigGlobEntry_Object = MibTableRow
cewredConfigGlobEntry = _CewredConfigGlobEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1, 1)
)
cewredConfigGlobEntry.setIndexNames(
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobIndex"),
)
if mibBuilder.loadTexts:
    cewredConfigGlobEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobEntry.setDescription("A collection of configuration entries. On the transmit side of a module an Entry of this table is created/deleted when the interface is associated/disassociated respectively with random early detection. On the receive side, an entry of this table is created or deleted when the entries representing cewredConfigGlobIndex is associated/disassociated respectively with random early detection. An entry in this table created only when the corresponding entry providing the value for cewredConfigGlobIndex is created in one of the following mapping tables: cewredTxTable, cewredRxIfTable, cewredRxTable, cewredRxMulticastTable. Deletion of this entry will not cause the deletion of the corresponding entry (entry providing cewredConfigGlobIndex) in the mapping tables.")
_CewredConfigGlobIndex_Type = CewredIndex
_CewredConfigGlobIndex_Object = MibTableColumn
cewredConfigGlobIndex = _CewredConfigGlobIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1, 1, 1),
    _CewredConfigGlobIndex_Type()
)
cewredConfigGlobIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewredConfigGlobIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobIndex.setDescription("Index into the cewredConfigGlobTable. For the managed systems which support WRED configuration on both transmit side and receive side, this index will be obtained by one of the following mapping table entries: cewredTxTable, cewredRxIfTable, cewredRxTable, cewredRxMulticastTable. This index will be obtained through cewredTxValue object in case of WRED applied on an interface on the transmit side. If WRED is applied on the receive side, this index will be obtained through cewredRxIfvalue if the module supports per module/interface queueing on the receive side, otherwise this index will be obtained through to cewredRxValue. For multicast on the receive side, this index will be obtained through cewredRxMulticastValue. For the managed systems, which only support interface level WRED configuration, this value can be equal to the ifIndex associated with the interface.")


class _CewredConfigGlobCosGroupName_Type(SnmpAdminString):
    """Custom type cewredConfigGlobCosGroupName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CewredConfigGlobCosGroupName_Type.__name__ = "SnmpAdminString"
_CewredConfigGlobCosGroupName_Object = MibTableColumn
cewredConfigGlobCosGroupName = _CewredConfigGlobCosGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1, 1, 2),
    _CewredConfigGlobCosGroupName_Type()
)
cewredConfigGlobCosGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigGlobCosGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobCosGroupName.setDescription("The name of the class of service queue group under which all WRED parameters are configured. For the managed systems, which do not support class of service queue groups, this value will be a zero length string.")
_CewredConfigGlobQueueWeight_Type = Unsigned32
_CewredConfigGlobQueueWeight_Object = MibTableColumn
cewredConfigGlobQueueWeight = _CewredConfigGlobQueueWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1, 1, 3),
    _CewredConfigGlobQueueWeight_Type()
)
cewredConfigGlobQueueWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigGlobQueueWeight.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobQueueWeight.setDescription("The decay factor for the queue average calculation. Numbers are 2's exponent up to 16. The smaller the number, the faster it decays.")
_CewredConfigGlobDscpPrec_Type = CewredRedMechanism
_CewredConfigGlobDscpPrec_Object = MibTableColumn
cewredConfigGlobDscpPrec = _CewredConfigGlobDscpPrec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1, 1, 4),
    _CewredConfigGlobDscpPrec_Type()
)
cewredConfigGlobDscpPrec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigGlobDscpPrec.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobDscpPrec.setDescription("The classification mechanism used by WRED - precedence or DSCP-based. This entry can't be modified if there exists corresponding entry with different RED mechanism in the following cewredConfigRedTable. For example for a given cewredConfigGlobIndex, if there exists precedence based configuration in the cewredConfigRedTable, this value can't be changed to dscp(2).")
_CewredConfigGlobRowStatus_Type = RowStatus
_CewredConfigGlobRowStatus_Object = MibTableColumn
cewredConfigGlobRowStatus = _CewredConfigGlobRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 1, 1, 5),
    _CewredConfigGlobRowStatus_Type()
)
cewredConfigGlobRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigGlobRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigGlobRowStatus.setDescription("The status of this conceptual row. This object is used for creating, modifying and deleting entries in the cewredConfigGlobTable. This value can be set to active(1) only if the corresponding row in one of the following mapping tables is having a row status value active(1): cewredTxTable, cewredRxIfTable, cewredRxTable, cewredRxMulticastTable.")
_CewredConfigRedTable_Object = MibTable
cewredConfigRedTable = _CewredConfigRedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cewredConfigRedTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedTable.setDescription("A table of WRED configuration values with respect to the IP precedence or DSCP value of packets.")
_CewredConfigRedEntry_Object = MibTableRow
cewredConfigRedEntry = _CewredConfigRedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1)
)
cewredConfigRedEntry.setIndexNames(
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobIndex"),
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredConfigRedValue"),
)
if mibBuilder.loadTexts:
    cewredConfigRedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedEntry.setDescription("WRED IP precedence/DSCP configuration table entry. If the WRED configuration is per interface based, an entry of this table is created/deleted when a combination of interface and cewredConfigRedValue is associated/disassociated respectively with random early detection. On the receive side, an entry of this table is created or deleted when a combination of entries representing cewredConfigGlobIndex and cewredConfigRedValue is associated/disassociated respectively with random early detection.")
_CewredConfigRedValue_Type = Unsigned32
_CewredConfigRedValue_Object = MibTableColumn
cewredConfigRedValue = _CewredConfigRedValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 1),
    _CewredConfigRedValue_Type()
)
cewredConfigRedValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewredConfigRedValue.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedValue.setDescription("The IP precedence or DSCP value of this entry.")
_CewredConfigRedQueueNumber_Type = CewredQueueNumber
_CewredConfigRedQueueNumber_Object = MibTableColumn
cewredConfigRedQueueNumber = _CewredConfigRedQueueNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 2),
    _CewredConfigRedQueueNumber_Type()
)
cewredConfigRedQueueNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigRedQueueNumber.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedQueueNumber.setDescription("The queue number of the distributed round robin queue associated with this RedValue. For each queue there are RED parameters associated with it depending upon its precedence or DSCP value. For the managed systems which do not support multiple distributed round robin queues, this number will be 1.")
_CewredConfigRedProfile_Type = CewredRedProfile
_CewredConfigRedProfile_Object = MibTableColumn
cewredConfigRedProfile = _CewredConfigRedProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 3),
    _CewredConfigRedProfile_Type()
)
cewredConfigRedProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigRedProfile.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedProfile.setDescription("The value of the WRED profile associated with the cewredConfigRedValue. This object value will be equal to the WRED profile value for the managed systems that support a mapping of many precedences or DSCP values to a WRED profile, otherwise this object value will be same as the precedence or DSCP value associated with this entry.")
_CewredConfigRedMinThreshold_Type = Unsigned32
_CewredConfigRedMinThreshold_Object = MibTableColumn
cewredConfigRedMinThreshold = _CewredConfigRedMinThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 4),
    _CewredConfigRedMinThreshold_Type()
)
cewredConfigRedMinThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigRedMinThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedMinThreshold.setUnits("packets")
if mibBuilder.loadTexts:
    cewredConfigRedMinThreshold.setDescription("The average queue depth at which WRED begins to drop packets. Below this value no packets will be dropped.")
_CewredConfigRedMaxThreshold_Type = Unsigned32
_CewredConfigRedMaxThreshold_Object = MibTableColumn
cewredConfigRedMaxThreshold = _CewredConfigRedMaxThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 5),
    _CewredConfigRedMaxThreshold_Type()
)
cewredConfigRedMaxThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigRedMaxThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedMaxThreshold.setUnits("packets")
if mibBuilder.loadTexts:
    cewredConfigRedMaxThreshold.setDescription("The average queue depth at which WRED may begin to drop all packets. Above this value all the packets will be dropped")
_CewredConfigRedPktsDropFract_Type = Unsigned32
_CewredConfigRedPktsDropFract_Object = MibTableColumn
cewredConfigRedPktsDropFract = _CewredConfigRedPktsDropFract_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 6),
    _CewredConfigRedPktsDropFract_Type()
)
cewredConfigRedPktsDropFract.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigRedPktsDropFract.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedPktsDropFract.setDescription("The fraction of packets to be dropped when the average queue depth is at cewredConfigRedMaxThreshold. The mark probability denominator maps to this object. For example if this value is 500, then one out of every 500 packets is to be dropped when the average queue length is at the maximum threshold.")
_CewredConfigRedRowStatus_Type = RowStatus
_CewredConfigRedRowStatus_Object = MibTableColumn
cewredConfigRedRowStatus = _CewredConfigRedRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 3, 2, 1, 7),
    _CewredConfigRedRowStatus_Type()
)
cewredConfigRedRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewredConfigRedRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewredConfigRedRowStatus.setDescription("The status of this conceptual row. This object is used for creating, modifying and deleting entries in the cewredConfigRedTable. This value can be set to active(1) only if the corresponding row in one of the following mapping tables is having a row status value active(1): cewredTxTable, cewredRxIfTable, cewredRxTable, cewredRxMulticastTable.")
_CewredQueue_ObjectIdentity = ObjectIdentity
cewredQueue = _CewredQueue_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4)
)
_CewredQueueParamTable_Object = MibTable
cewredQueueParamTable = _CewredQueueParamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cewredQueueParamTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamTable.setDescription("A table of WRED queue parameters.")
_CewredQueueParamEntry_Object = MibTableRow
cewredQueueParamEntry = _CewredQueueParamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1)
)
cewredQueueParamEntry.setIndexNames(
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobIndex"),
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredQueueParamNumber"),
)
if mibBuilder.loadTexts:
    cewredQueueParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamEntry.setDescription("An entry in the table of WRED queue parameters. Entries represent the queue parameters of the distributed round robin queues.")
_CewredQueueParamNumber_Type = CewredQueueNumber
_CewredQueueParamNumber_Object = MibTableColumn
cewredQueueParamNumber = _CewredQueueParamNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1, 1),
    _CewredQueueParamNumber_Type()
)
cewredQueueParamNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewredQueueParamNumber.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamNumber.setDescription("The queue number associated with this entry. There can be multiple distributed round robin queues exists on the transmit side as well as on the receive side of the managed system. For each queue there are WRED parameters associated with it depend upon its precedence or DSCP value. For the managed systems which do not support multiple distributed round robin queues this number will be 1.")
_CewredQueueParamWeight_Type = Unsigned32
_CewredQueueParamWeight_Object = MibTableColumn
cewredQueueParamWeight = _CewredQueueParamWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1, 2),
    _CewredQueueParamWeight_Type()
)
cewredQueueParamWeight.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewredQueueParamWeight.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamWeight.setDescription("The weight of this queue. The weights give a relative bandwidth for each queue when there is congestion. The distributed round robin algorithm dequeues data from each queue for processing depending upon its weight.")
_CewredQueueParamAverage_Type = Gauge32
_CewredQueueParamAverage_Object = MibTableColumn
cewredQueueParamAverage = _CewredQueueParamAverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1, 3),
    _CewredQueueParamAverage_Type()
)
cewredQueueParamAverage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredQueueParamAverage.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamAverage.setUnits("packets")
if mibBuilder.loadTexts:
    cewredQueueParamAverage.setDescription("The computed queue average length. This value is based on the Exponential weighting factor (cewredConfigGlobQueueWeight), the old average length of the queue and current queue size.")
_CewredQueueParamMaxAverage_Type = Gauge32
_CewredQueueParamMaxAverage_Object = MibTableColumn
cewredQueueParamMaxAverage = _CewredQueueParamMaxAverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1, 4),
    _CewredQueueParamMaxAverage_Type()
)
cewredQueueParamMaxAverage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewredQueueParamMaxAverage.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamMaxAverage.setUnits("packets")
if mibBuilder.loadTexts:
    cewredQueueParamMaxAverage.setDescription("Historically maximum value of cewredQueueParamAverage. Write is required only to clear this object, i.e, this object can only be set to zero.")
_CewredQueueParamDepth_Type = Gauge32
_CewredQueueParamDepth_Object = MibTableColumn
cewredQueueParamDepth = _CewredQueueParamDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1, 5),
    _CewredQueueParamDepth_Type()
)
cewredQueueParamDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredQueueParamDepth.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamDepth.setUnits("packets")
if mibBuilder.loadTexts:
    cewredQueueParamDepth.setDescription("The number of packets currently withheld in the queue and awaiting transmission.")
_CewredQueueParamMaxDepth_Type = Gauge32
_CewredQueueParamMaxDepth_Object = MibTableColumn
cewredQueueParamMaxDepth = _CewredQueueParamMaxDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 4, 1, 1, 6),
    _CewredQueueParamMaxDepth_Type()
)
cewredQueueParamMaxDepth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewredQueueParamMaxDepth.setStatus("current")
if mibBuilder.loadTexts:
    cewredQueueParamMaxDepth.setUnits("packets")
if mibBuilder.loadTexts:
    cewredQueueParamMaxDepth.setDescription("Historically maximum value of cewredQueueParamDepth. Write is required only to clear this object, i.e, this object can only be set to zero.")
_CewredStat_ObjectIdentity = ObjectIdentity
cewredStat = _CewredStat_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5)
)
_CewredStatTable_Object = MibTable
cewredStatTable = _CewredStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cewredStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatTable.setDescription("A table of WRED status information with respect to the IP precedence or DSCP value of packets.")
_CewredStatEntry_Object = MibTableRow
cewredStatEntry = _CewredStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1)
)
cewredStatEntry.setIndexNames(
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobIndex"),
    (0, "CISCO-ENHANCED-WRED-MIB", "cewredStatRedProfile"),
)
if mibBuilder.loadTexts:
    cewredStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatEntry.setDescription("The WRED status information entry.")
_CewredStatRedProfile_Type = CewredRedProfile
_CewredStatRedProfile_Object = MibTableColumn
cewredStatRedProfile = _CewredStatRedProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 1),
    _CewredStatRedProfile_Type()
)
cewredStatRedProfile.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewredStatRedProfile.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatRedProfile.setDescription("The value of the WRED profile associated with the entry. This value will be equal to the WRED profile value for the managed systems that support a mapping of many precedences or DSCP values to a WRED profile, otherwise this object value will be same as the precedence or DSCP value.")
_CewredStatSwitchedPkts_Type = Counter32
_CewredStatSwitchedPkts_Object = MibTableColumn
cewredStatSwitchedPkts = _CewredStatSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 2),
    _CewredStatSwitchedPkts_Type()
)
cewredStatSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredStatSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cewredStatSwitchedPkts.setDescription("The number of packets output by WRED.")
_CewredStatRandomFilteredPkts_Type = Counter32
_CewredStatRandomFilteredPkts_Object = MibTableColumn
cewredStatRandomFilteredPkts = _CewredStatRandomFilteredPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 3),
    _CewredStatRandomFilteredPkts_Type()
)
cewredStatRandomFilteredPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredStatRandomFilteredPkts.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatRandomFilteredPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cewredStatRandomFilteredPkts.setDescription("The number of packets filtered/dropped when average queue length exceeds cewredRedConfigMinThreshold and less than cewredConfigRedMaxThreshold and meet a defined random drop policy pointed by the WRED config tables.")
_CewredStatMaxFilteredPkts_Type = Counter32
_CewredStatMaxFilteredPkts_Object = MibTableColumn
cewredStatMaxFilteredPkts = _CewredStatMaxFilteredPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 4),
    _CewredStatMaxFilteredPkts_Type()
)
cewredStatMaxFilteredPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredStatMaxFilteredPkts.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatMaxFilteredPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cewredStatMaxFilteredPkts.setDescription("The number of packets filtered/dropped when average queue length exceeds cewredConfigRedMaxThreshold.")
_CewredStatSwitchedPkts64_Type = Counter64
_CewredStatSwitchedPkts64_Object = MibTableColumn
cewredStatSwitchedPkts64 = _CewredStatSwitchedPkts64_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 5),
    _CewredStatSwitchedPkts64_Type()
)
cewredStatSwitchedPkts64.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredStatSwitchedPkts64.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatSwitchedPkts64.setUnits("packets")
if mibBuilder.loadTexts:
    cewredStatSwitchedPkts64.setDescription("The number of packets output by WRED. This object is a 64-bit version of cewredStatSwitchedPkts.")
_CewredStatRandomFilteredPkts64_Type = Counter64
_CewredStatRandomFilteredPkts64_Object = MibTableColumn
cewredStatRandomFilteredPkts64 = _CewredStatRandomFilteredPkts64_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 6),
    _CewredStatRandomFilteredPkts64_Type()
)
cewredStatRandomFilteredPkts64.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredStatRandomFilteredPkts64.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatRandomFilteredPkts64.setUnits("packets")
if mibBuilder.loadTexts:
    cewredStatRandomFilteredPkts64.setDescription("The number of packets filtered/dropped when average queue length exceeds cewredRedConfigMinThreshold and less than cewredConfigRedMaxThreshold and meet a defined random drop policy pointed by the WRED config tables. This object is a 64-bit version of cewredStatRandomFilteredPkts.")
_CewredStatMaxFilteredPkts64_Type = Counter64
_CewredStatMaxFilteredPkts64_Object = MibTableColumn
cewredStatMaxFilteredPkts64 = _CewredStatMaxFilteredPkts64_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 1, 5, 1, 1, 7),
    _CewredStatMaxFilteredPkts64_Type()
)
cewredStatMaxFilteredPkts64.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewredStatMaxFilteredPkts64.setStatus("current")
if mibBuilder.loadTexts:
    cewredStatMaxFilteredPkts64.setUnits("packets")
if mibBuilder.loadTexts:
    cewredStatMaxFilteredPkts64.setDescription("The number of packets filtered/dropped when average queue length exceeds cewredConfigRedMaxThreshold. This object is a 64-bit version of cewredStatMaxFilteredPkts.")
_CewredMIBConformance_ObjectIdentity = ObjectIdentity
cewredMIBConformance = _CewredMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3)
)
_CewredMIBCompliances_ObjectIdentity = ObjectIdentity
cewredMIBCompliances = _CewredMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 1)
)
_CewredMIBGroups_ObjectIdentity = ObjectIdentity
cewredMIBGroups = _CewredMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2)
)

# Managed Objects groups

ciscoEnhancedWredGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 1)
)
ciscoEnhancedWredGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobQueueWeight"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobDscpPrec"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobRowStatus"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigRedMinThreshold"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigRedMaxThreshold"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigRedPktsDropFract"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigRedRowStatus"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredQueueParamAverage"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredStatRandomFilteredPkts"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredStatMaxFilteredPkts"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredStatRandomFilteredPkts64"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredStatMaxFilteredPkts64"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredGroup.setDescription("A collection of objects providing WRED monitoring feature.")

ciscoEnhancedWredDrrQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 2)
)
ciscoEnhancedWredDrrQueueGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredConfigRedQueueNumber"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredQueueParamWeight"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredQueueParamMaxAverage"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredQueueParamDepth"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredQueueParamMaxDepth"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredDrrQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredDrrQueueGroup.setDescription("A collection of objects providing distributed round robin queue parameters.")

ciscoEnhancedWredStatCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 3)
)
ciscoEnhancedWredStatCountGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredStatSwitchedPkts"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredStatSwitchedPkts64"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredStatCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredStatCountGroup.setDescription("A collection of objects providing random early detection/drop statistics.")

ciscoEnhancedWredCosQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 4)
)
ciscoEnhancedWredCosQueueGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredConfigGlobCosGroupName"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredConfigRedProfile"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredCosQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredCosQueueGroup.setDescription("A collection of objects providing class of service information.")

ciscoEnhancedWredTxInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 5)
)
ciscoEnhancedWredTxInfoGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredTxValue"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredTxRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredTxInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredTxInfoGroup.setDescription("A collection of objects providing transmit side WRED information.")

ciscoEnhancedWredRxIfInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 6)
)
ciscoEnhancedWredRxIfInfoGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredRxIfValue"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredRxIfRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredRxIfInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredRxIfInfoGroup.setDescription("A collection of objects providing receive side WRED information, with the modules supporting per interface queueing.")

ciscoEnhancedWredRxInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 7)
)
ciscoEnhancedWredRxInfoGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredRxValue"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredRxRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredRxInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredRxInfoGroup.setDescription("A collection of objects providing receive side WRED information, with the modules supporting per module queueing.")

ciscoEnhancedWredRxMcInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 2, 8)
)
ciscoEnhancedWredRxMcInfoGroup.setObjects(
      *(("CISCO-ENHANCED-WRED-MIB", "cewredRxMulticastValue"),
        ("CISCO-ENHANCED-WRED-MIB", "cewredRxMulticastRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedWredRxMcInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnhancedWredRxMcInfoGroup.setDescription("A collection of objects providing receive side WRED information, with the modules supporting multicast queueing.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cewredMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 222, 3, 1, 1)
)
cewredMIBCompliance.setObjects(
    ("CISCO-ENHANCED-WRED-MIB", "ciscoEnhancedWredGroup")
)
if mibBuilder.loadTexts:
    cewredMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cewredMIBCompliance.setDescription("The compliance statement for entities which implement WRED.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENHANCED-WRED-MIB",
    **{"CewredQueueNumber": CewredQueueNumber,
       "CewredRedMechanism": CewredRedMechanism,
       "CewredRedProfile": CewredRedProfile,
       "CewredIndex": CewredIndex,
       "ciscoEnhancedWredMIB": ciscoEnhancedWredMIB,
       "cewredMIBNotifications": cewredMIBNotifications,
       "ciscoEnhancedWredMIBObjects": ciscoEnhancedWredMIBObjects,
       "cewredTx": cewredTx,
       "cewredTxTable": cewredTxTable,
       "cewredTxEntry": cewredTxEntry,
       "cewredTxValue": cewredTxValue,
       "cewredTxRowStatus": cewredTxRowStatus,
       "cewredRx": cewredRx,
       "cewredRxIfTable": cewredRxIfTable,
       "cewredRxIfEntry": cewredRxIfEntry,
       "cewredRxIfValue": cewredRxIfValue,
       "cewredRxIfRowStatus": cewredRxIfRowStatus,
       "cewredRxTable": cewredRxTable,
       "cewredRxEntry": cewredRxEntry,
       "cewredRxSourceId": cewredRxSourceId,
       "cewredRxDestId": cewredRxDestId,
       "cewredRxValue": cewredRxValue,
       "cewredRxRowStatus": cewredRxRowStatus,
       "cewredRxMulticastTable": cewredRxMulticastTable,
       "cewredRxMulticastEntry": cewredRxMulticastEntry,
       "cewredRxMulticastValue": cewredRxMulticastValue,
       "cewredRxMulticastRowStatus": cewredRxMulticastRowStatus,
       "cewredConfig": cewredConfig,
       "cewredConfigGlobTable": cewredConfigGlobTable,
       "cewredConfigGlobEntry": cewredConfigGlobEntry,
       "cewredConfigGlobIndex": cewredConfigGlobIndex,
       "cewredConfigGlobCosGroupName": cewredConfigGlobCosGroupName,
       "cewredConfigGlobQueueWeight": cewredConfigGlobQueueWeight,
       "cewredConfigGlobDscpPrec": cewredConfigGlobDscpPrec,
       "cewredConfigGlobRowStatus": cewredConfigGlobRowStatus,
       "cewredConfigRedTable": cewredConfigRedTable,
       "cewredConfigRedEntry": cewredConfigRedEntry,
       "cewredConfigRedValue": cewredConfigRedValue,
       "cewredConfigRedQueueNumber": cewredConfigRedQueueNumber,
       "cewredConfigRedProfile": cewredConfigRedProfile,
       "cewredConfigRedMinThreshold": cewredConfigRedMinThreshold,
       "cewredConfigRedMaxThreshold": cewredConfigRedMaxThreshold,
       "cewredConfigRedPktsDropFract": cewredConfigRedPktsDropFract,
       "cewredConfigRedRowStatus": cewredConfigRedRowStatus,
       "cewredQueue": cewredQueue,
       "cewredQueueParamTable": cewredQueueParamTable,
       "cewredQueueParamEntry": cewredQueueParamEntry,
       "cewredQueueParamNumber": cewredQueueParamNumber,
       "cewredQueueParamWeight": cewredQueueParamWeight,
       "cewredQueueParamAverage": cewredQueueParamAverage,
       "cewredQueueParamMaxAverage": cewredQueueParamMaxAverage,
       "cewredQueueParamDepth": cewredQueueParamDepth,
       "cewredQueueParamMaxDepth": cewredQueueParamMaxDepth,
       "cewredStat": cewredStat,
       "cewredStatTable": cewredStatTable,
       "cewredStatEntry": cewredStatEntry,
       "cewredStatRedProfile": cewredStatRedProfile,
       "cewredStatSwitchedPkts": cewredStatSwitchedPkts,
       "cewredStatRandomFilteredPkts": cewredStatRandomFilteredPkts,
       "cewredStatMaxFilteredPkts": cewredStatMaxFilteredPkts,
       "cewredStatSwitchedPkts64": cewredStatSwitchedPkts64,
       "cewredStatRandomFilteredPkts64": cewredStatRandomFilteredPkts64,
       "cewredStatMaxFilteredPkts64": cewredStatMaxFilteredPkts64,
       "cewredMIBConformance": cewredMIBConformance,
       "cewredMIBCompliances": cewredMIBCompliances,
       "cewredMIBCompliance": cewredMIBCompliance,
       "cewredMIBGroups": cewredMIBGroups,
       "ciscoEnhancedWredGroup": ciscoEnhancedWredGroup,
       "ciscoEnhancedWredDrrQueueGroup": ciscoEnhancedWredDrrQueueGroup,
       "ciscoEnhancedWredStatCountGroup": ciscoEnhancedWredStatCountGroup,
       "ciscoEnhancedWredCosQueueGroup": ciscoEnhancedWredCosQueueGroup,
       "ciscoEnhancedWredTxInfoGroup": ciscoEnhancedWredTxInfoGroup,
       "ciscoEnhancedWredRxIfInfoGroup": ciscoEnhancedWredRxIfInfoGroup,
       "ciscoEnhancedWredRxInfoGroup": ciscoEnhancedWredRxInfoGroup,
       "ciscoEnhancedWredRxMcInfoGroup": ciscoEnhancedWredRxMcInfoGroup}
)
